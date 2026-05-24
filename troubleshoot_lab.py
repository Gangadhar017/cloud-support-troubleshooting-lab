#!/usr/bin/env python3
import os
import sys
import time

def print_slow(text, delay=0.01):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class Scenario:
    def __init__(self, name, difficulty, ticket_id, description, hints, commands_dict, solution_cmd, success_msg):
        self.name = name
        self.difficulty = difficulty
        self.ticket_id = ticket_id
        self.description = description
        self.hints = hints
        self.commands_dict = commands_dict
        self.solution_cmd = solution_cmd
        self.success_msg = success_msg
        self.solved = False

    def start(self):
        clear_screen()
        print("=" * 80)
        print(f" TICKET DETECTED: {self.ticket_id} | {self.name} ")
        print(f" Difficulty: {self.difficulty}")
        print("=" * 80)
        print(f"\n[DESCRIPTION]\n{self.description}\n")
        print("=" * 80)
        print("Type 'hints' for assistance, 'exit' to return to the main menu, or 'status' to review the ticket.")
        print("=" * 80)
        
        while not self.solved:
            user_input = input(f"\n[{self.ticket_id}] cloud-support-shell$ ").strip().lower()
            
            if not user_input:
                continue
            
            if user_input == 'exit':
                print("\nExiting scenario...")
                time.sleep(1)
                break
                
            elif user_input == 'hints':
                print("\n=== SYSTEM HINTS ===")
                for i, hint in enumerate(self.hints, 1):
                    print(f"{i}. {hint}")
                print("====================")
                
            elif user_input == 'status':
                print(f"\n[DESCRIPTION]\n{self.description}\n")
                
            elif user_input == self.solution_cmd:
                print_slow("\nExecuting resolution command...")
                time.sleep(1.5)
                print(self.commands_dict[user_input])
                print_slow(f"\n🎉 SUCCESS! {self.success_msg}\n")
                self.solved = True
                input("Press Enter to continue back to the main menu...")
                
            elif user_input in self.commands_dict:
                print(f"\nExecuting: {user_input}")
                time.sleep(0.5)
                print("-" * 60)
                print(self.commands_dict[user_input])
                print("-" * 60)
                
            else:
                print(f"\nCommand '{user_input}' not found. Type 'help' for simulated utility listing.")
                if user_input == 'help':
                    print("\nSimulated Utilities Available:")
                    for cmd in self.commands_dict.keys():
                        print(f" - {cmd}")
                    print(" - hints (show helpful hints)")
                    print(" - status (re-read the ticket description)")
                    print(" - exit (go back to main menu)")

def build_scenarios():
    # Scenario A: Frozen API Gateway (Memory leak)
    a_desc = (
        "Reporter: E-Commerce Production Alerting System\n"
        "Severity: SEV-1 (High Business Impact)\n\n"
        "Symptom:\n"
        "Customers are experiencing extreme delay and Gateway timeouts on the checkout page.\n"
        "Diagnostic alerts report that VM 'prod-api-gateway-01' is running at 99% Memory utilization.\n"
        "We need you to identify the culprit process and kill it to restore API gateway health."
    )
    a_hints = [
        "Use 'free -m' to check current system memory allocation statistics.",
        "Use 'ps aux' or 'top' to view active processes and find the PID consuming the memory leak.",
        "Notice that a Node.js background process called 'leak_memory.js' has a PID of 4410 and is consuming 89% RAM.",
        "Use 'kill -9 4410' to force terminate the leaking process."
    ]
    a_commands = {
        "free -m": (
            "              total        used        free      shared  buff/cache   available\n"
            "Mem:           8192        8110          12          54          70          35\n"
            "Swap:          2048        1994          54"
        ),
        "df -h": (
            "Filesystem      Size  Used Avail Use% Mounted on\n"
            "/dev/sda1        40G   18G   22G  45% /"
        ),
        "ps aux": (
            "USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND\n"
            "root         1  0.0  0.1  12820  1104 ?        Ss   May24   0:02 /sbin/init\n"
            "nginx      822  0.1  0.5  82344  4210 ?        S    May24   0:15 nginx: worker process\n"
            "postgres  1040  0.2  1.2 245108  9820 ?        Ss   May24   0:44 postgres: background writer\n"
            "app-user  4410 42.1 89.2 811204 730240 ?       Sl   14:22  42:10 node --expose-gc leak_memory.js\n"
            "root      5210  0.0  0.1  18420  1210 pts/0    R+   15:30   0:00 ps aux"
        ),
        "top": (
            "Tasks:  82 total,   1 running,  81 sleeping,   0 stopped,   0 zombie\n"
            "%Cpu(s): 42.4 us,  1.2 sy,  0.0 ni, 56.4 id,  0.0 wa,  0.0 hi,  0.0 si\n"
            "MiB Mem :   8192.0 total,     12.0 free,   8110.0 used,     70.0 buff/cache\n\n"
            "  PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND\n"
            " 4410 app-user  20   0  811204 730240   8122 S  42.1  89.2  42:10.12 node\n"
            " 1040 postgres  20   0  245108   9820   4420 S   0.2   1.2   0:44.11 postgres\n"
            "  822 nginx     20   0   82344   4210   2210 S   0.1   0.5   0:15.02 nginx"
        ),
        "kill -9 4410": "Process 4410 (node leak_memory.js) terminated successfully.",
        "systemctl status nginx": "● nginx.service - A high performance web server and a reverse proxy server\n   Active: active (running) since Sat 2026-05-23 11:20:10 UTC; 1 day ago"
    }
    scen_a = Scenario(
        name="The Frozen API Gateway (RAM Leak)",
        difficulty="Easy",
        ticket_id="INC-2026-A",
        description=a_desc,
        hints=a_hints,
        commands_dict=a_commands,
        solution_cmd="kill -9 4410",
        success_msg="You terminated the leaking Node.js process. Memory dropped to a normal 14%! The API Gateway is fully responsive."
    )

    # Scenario B: 502 Bad Gateway
    b_desc = (
        "Reporter: Customer Success Desk\n"
        "Severity: SEV-2 (Moderate Corporate Impact)\n\n"
        "Symptom:\n"
        "Internal staff are receiving a '502 Bad Gateway' error when trying to access the ticketing dashboard.\n"
        "The reverse proxy (Nginx) is running, but it cannot connect to the backend server.\n"
        "You need to inspect the logs, find out why the backend is disconnected, and restart the necessary services."
    )
    b_hints = [
        "First check the web server log file by using 'cat /var/log/nginx/error.log' or running a 'grep' command.",
        "Look at the error message: Nginx failed to connect to upstream '127.0.0.1:5000' (Connection Refused).",
        "This indicates the Python/Flask backend listening on port 5000 is not running.",
        "Check backend service status using 'systemctl status backend'.",
        "Start the backend application service by running 'systemctl start backend'."
    ]
    b_commands = {
        "cat /var/log/nginx/error.log": (
            "2026/05/24 22:15:02 [error] 822#822: *142 connect() failed (111: Connection refused) "
            "while connecting to upstream, client: 192.168.1.52, server: ticketing.internal, "
            "request: \"GET /dashboard HTTP/1.1\", upstream: \"http://127.0.0.1:5000/dashboard\""
        ),
        "grep error /var/log/nginx/error.log": (
            "2026/05/24 22:15:02 [error] 822#822: *142 connect() failed (111: Connection refused) while connecting..."
        ),
        "systemctl status nginx": (
            "● nginx.service - A high performance web server\n"
            "   Active: active (running) since May 23 11:20:10 UTC"
        ),
        "systemctl status backend": (
            "● backend.service - Ticketing API Backend\n"
            "   Loaded: loaded (/etc/systemd/system/backend.service; enabled; vendor preset: enabled)\n"
            "   Active: inactive (dead)\n\n"
            "May 24 21:04:12 server systemd[1]: Stopping Ticketing API Backend...\n"
            "May 24 21:04:13 server systemd[1]: backend.service: Succeeded."
        ),
        "systemctl start backend": (
            "Starting backend.service... Done.\n"
            "Checking service socket connection on Port 5000... Connected!"
        )
    }
    scen_b = Scenario(
        name="The Mysterious 502 Bad Gateway",
        difficulty="Medium",
        ticket_id="INC-2026-B",
        description=b_desc,
        hints=b_hints,
        commands_dict=b_commands,
        solution_cmd="systemctl start backend",
        success_msg="You started the backend API server. The Nginx reverse proxy can now connect successfully, resolving the 502 error!"
    )

    # Scenario C: Database Deadlock
    c_desc = (
        "Reporter: Payment Transaction Engine\n"
        "Severity: SEV-1 (Critical Business Impact)\n\n"
        "Symptom:\n"
        "All database transactions on the payments ledger are hanging indefinitely. Customer checkouts are timing out.\n"
        "We suspect a query block or lock leak. You need to access the database console, check active connections,\n"
        "identify the blocked query transaction (PID), and terminate it to restore write access."
    )
    c_hints = [
        "First, enter the database CLI by executing 'psql'.",
        "Inside the psql environment, view the active sessions by querying the stats table: 'select pid, state, query, wait_event_type from pg_stat_activity;'",
        "Examine the query states: Notice there is a long-standing active query with PID 2244 marked as state='active' and wait_event_type='Lock' running 'UPDATE accounts SET balance = balance - 100 WHERE id = 12;'.",
        "It is blocking all checkout processes. Terminate it using 'select pg_terminate_backend(2244);'."
    ]
    c_commands = {
        "psql": (
            "psql (16.2)\n"
            "Type \"help\" for help.\n\n"
            "postgres=# "
        ),
        "select pid, state, query, wait_event_type from pg_stat_activity;": (
            " pid  | state  |                            query                            | wait_event_type \n"
            "------+--------+-------------------------------------------------------------+-----------------\n"
            " 1040 | idle   | SELECT * FROM products LIMIT 10;                            | \n"
            " 2244 | active | UPDATE accounts SET balance = balance - 100 WHERE id = 12;  | Lock\n"
            " 2894 | active | INSERT INTO transaction_ledger (id, status) VALUES (1, 'p') | Lock\n"
            " 3302 | active | SELECT pid, state, query, wait_event_type from pg_stat...  | \n"
            "(4 rows)"
        ),
        "select pg_terminate_backend(2244);": (
            " pg_terminate_backend \n"
            "----------------------\n"
            " t\n"
            "(1 row)\n\n"
            "Transaction released. Locks cleared."
        )
    }
    scen_c = Scenario(
        name="Database Deadlock Incident",
        difficulty="Hard",
        ticket_id="INC-2026-C",
        description=c_desc,
        hints=c_hints,
        commands_dict=c_commands,
        solution_cmd="select pg_terminate_backend(2244);",
        success_msg="You terminated the lock-holding database backend (PID 2244). The transaction ledger immediately processed all queues!"
    )

    return [scen_a, scen_b, scen_c]

def display_menu(scenarios):
    clear_screen()
    print("=" * 80)
    print(" 🛠️  ENTERPRISE CLOUD & SYSTEMS TROUBLESHOOTING SIMULATOR  🛠️ ")
    print("=" * 80)
    print("\nSelect a ticket to begin investigation:\n")
    for i, s in enumerate(scenarios, 1):
        status = "✅ SOLVED" if s.solved else "❌ UNRESOLVED"
        print(f"  {i}. [{s.ticket_id}] {s.name:<40} | Diff: {s.difficulty:<8} | Status: {status}")
    print("\n  4. Exit Simulator")
    print("\n" + "=" * 80)

def main():
    scenarios = build_scenarios()
    
    while True:
        display_menu(scenarios)
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == '1':
            scenarios[0].start()
        elif choice == '2':
            scenarios[1].start()
        elif choice == '3':
            scenarios[2].start()
        elif choice == '4':
            print_slow("\nThank you for using the Cloud Troubleshooting Lab. Keep engineering!")
            sys.exit(0)
        else:
            print("\nInvalid selection. Try again...")
            time.sleep(1)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting Lab. Keep debugging!")
        sys.exit(0)
