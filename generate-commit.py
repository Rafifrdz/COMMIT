import os
import random
import datetime

def generate_commit(dateStart, dateEnd, fill_rate=0.6, max_commits_per_day=20):
    dateStart = datetime.datetime.strptime(dateStart, "%Y-%m-%d")
    dateEnd = datetime.datetime.strptime(dateEnd, "%Y-%m-%d")
    delta = datetime.timedelta(days=1)
    skip_probability = 1 - fill_rate

    while dateStart <= dateEnd:
        # skip random hari biar ga 100% penuh
        if random.random() < skip_probability:
            dateStart += delta
            continue

        commits_today = random.randint(1, max_commits_per_day)

        for _ in range(commits_today):
            hour = random.randint(8, 22)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            commit_time = dateStart.replace(hour=hour, minute=minute, second=second)

            with open("commit.txt", "a") as file:
                file.write("Commit: " + commit_time.strftime("%Y-%m-%d %H:%M:%S") + "\n")

            os.system("git add .")
            os.system(
                'git commit --date="' + commit_time.strftime("%Y-%m-%dT%H:%M:%S") +
                '" -m "Update: ' + commit_time.strftime("%Y-%m-%d") + '"'
            )

        print(f"{dateStart.strftime('%Y-%m-%d')}: {commits_today} commit(s)")
        dateStart += delta

    os.system("git push origin main")

generate_commit("2026-01-01", "2026-09-04", fill_rate=0.6, max_commits_per_day=20)