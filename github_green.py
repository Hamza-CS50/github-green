import os
import subprocess
from datetime import datetime, timedelta

def run_command(command, env=None):
    subprocess.run(command, shell=True, env=env, check=True)

def fill_entire_graph():
    os.makedirs("daily-logs", exist_ok=True)
    start_date = datetime(2025, 11, 1)
    end_date = datetime.now()
    total_days = (end_date - start_date).days + 1

    print(f"Creating commits for all {total_days} days (Nov 1, 2025 to today)...")

    for i in range(total_days):
        target_date = start_date + timedelta(days=i)
        date_str = target_date.strftime("%Y-%m-%d")
        log_file = f"daily-logs/{date_str}.md"
        iso_date = target_date.replace(hour=12, minute=0, second=0).strftime("%Y-%m-%dT%H:%M:%S+05:00")

        with open(log_file, "w") as f:
            f.write(f"Daily log for {date_str}\n")

        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = iso_date
        env["GIT_COMMITTER_DATE"] = iso_date

        run_command(f"git add {log_file}", env=env)
        run_command(f'git commit -q -m "Log: {date_str}"', env=env)

    print("Pushing all commits to GitHub...")
    run_command("git push -f -u origin main")
    print("SUCCESS! Refresh your GitHub profile now.")

if __name__ == "__main__":
    fill_entire_graph()
