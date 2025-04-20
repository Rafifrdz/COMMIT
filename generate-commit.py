import os
import datetime

# Pattern RAFI: 1 = hari commit (ditimpa 10 commit), 0 = biarkan saja
PATTERN = [
    "111100011100111110111", # Sunday
    "100010100010100000010", # Monday
    "100010100010100000010", # Tuesday
    "111100111110111100010", # Wednesday
    "100100100010100000010", # Thursday
    "100010100010100000010", # Friday
    "100010100010100000111", # Saturday
]

def generate_rafi_commits(start_date_str, pattern):
    start_date = datetime.datetime.strptime(start_date_str, "%Y-%m-%d")
    num_weeks = len(pattern[0])
    
    for week_idx in range(num_weeks):
        for day_idx in range(7):
            # Jika polanya 1, kita akan tambahkan 10 commit di hari tersebut
            # Jika polanya 0, kita akan lewati dan biarkan history yang lama apa adanya
            if pattern[day_idx][week_idx] == '1':
                delta_days = (week_idx * 7) + day_idx
                current_date = start_date + datetime.timedelta(days=delta_days)
                
                commits_today = 10
                
                for commit_idx in range(commits_today):
                    # Set waktu jam 12 ke atas agar rapi
                    commit_time = current_date.replace(hour=12 + (commit_idx % 10), minute=0, second=0)
                    
                    with open("commit.txt", "a") as file:
                        file.write(f"Commit RAFI: {commit_time.strftime('%Y-%m-%d %H:%M:%S')}\n")
                    
                    os.system("git add .")
                    os.system(
                        f'git commit --date="{commit_time.strftime("%Y-%m-%dT%H:%M:%S")}" '
                        f'-m "Update RAFI Pattern: {commit_time.strftime("%Y-%m-%d")}"'
                    )
                
                print(f"Menambahkan {commits_today} commit pada {current_date.strftime('%Y-%m-%d')} (Tulisan RAFI)")

    os.system("git push origin main")

# Mulai dari 20 April 2025 agar pas di tengah tahun
generate_rafi_commits("2025-04-20", PATTERN)