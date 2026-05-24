# 🗄️ Relational Database Diagnostics & SQL Runbook

In enterprise cloud support, databases are often the most critical bottleneck. This runbook details how to query system metrics, identify slow-running queries, and clear locks/deadlocks safely.

---

## 1. Monitoring Active PostgreSQL Connections

To see what queries are running right now, what state they are in, and whether they are blocked, query the `pg_stat_activity` system catalog table:

```sql
SELECT pid, 
       usename, 
       client_addr, 
       state, 
       wait_event_type, 
       query 
FROM pg_stat_activity
WHERE state != 'idle';
```

### State Indicators:
* **`active`**: The query is executing.
* **`idle`**: The connection is open but doing nothing.
* **`idle in transaction`**: A transaction block was started (`BEGIN`) but has not yet been committed (`COMMIT`) or rolled back. **This is highly dangerous** as it holds locks on tables, preventing other queries from writing.

---

## 2. Resolving Locks and Deadlocks

When a query hangs indefinitely, it is often waiting for a lock held by another process.

### Finding Blocked Queries:
```sql
SELECT blocked_locks.pid     AS blocked_pid,
       blocked_activity.usename  AS blocked_user,
       blocking_locks.pid    AS blocking_pid,
       blocking_activity.usename AS blocking_user,
       blocked_activity.query    AS blocked_statement,
       blocking_activity.query   AS current_statement_in_blocking_process
FROM  pg_catalog.pg_locks         blocked_locks
JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
JOIN pg_catalog.pg_locks         blocking_locks 
    ON blocking_locks.locktype = blocked_locks.locktype
    AND blocking_locks.database IS NOT DISTINCT FROM blocked_locks.database
    AND blocking_locks.relation IS NOT DISTINCT FROM blocked_locks.relation
    AND blocking_locks.page IS NOT DISTINCT FROM blocked_locks.page
    AND blocking_locks.tuple IS NOT DISTINCT FROM blocked_locks.tuple
    AND blocking_locks.virtualxid IS NOT DISTINCT FROM blocked_locks.virtualxid
    AND blocking_locks.transactionid IS NOT DISTINCT FROM blocked_locks.transactionid
    AND blocking_locks.classid IS NOT DISTINCT FROM blocked_locks.classid
    AND blocking_locks.objid IS NOT DISTINCT FROM blocked_locks.objid
    AND blocking_locks.objsubid IS NOT DISTINCT FROM blocked_locks.objsubid
    AND blocking_locks.pid != blocked_locks.pid
JOIN pg_catalog.pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
WHERE NOT blocked_locks.granted;
```

---

## 3. Terminating Problematic Database Sessions

If you identify a query that is deadlocking your application or leaking resources, you have two tools to safely terminate it from your psql database console:

### Option A: Cancel the Active Query
This stops the current executing query but **keeps the connection open**. Use this first to avoid disrupting connection pools.
```sql
SELECT pg_cancel_backend(1422); -- replace 1422 with the target PID
```

### Option B: Terminate the Connection (Force Kill)
This kills the query and **disconnects the client session completely**. Use this if the query is in a hung state or `idle in transaction` state.
```sql
SELECT pg_terminate_backend(1422); -- replace 1422 with the target PID
```
