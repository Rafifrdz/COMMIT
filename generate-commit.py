import os
import datetime

def generate_commit(dateStart, dateEnd):
    dateStart = datetime.datetime.strptime(dateStart, "%Y-%m-%d")
    dateEnd = datetime.datetime.strptime(dateEnd, "%Y-%m-%d")
    delta = datetime.timedelta(days=1)
    while dateStart <= dateEnd:
        print(dateStart.strftime("%Y-%m-%d"))

        file = open("commit.txt", "a")
        file.write("Commit: " + dateStart.strftime("%Y-%m-%d") + "\n")
        file.close()

        os.system("git add .")
        os.system('git commit --date="' + dateStart.strftime("%Y-%m-%d") + 'T12:00:00" -m "Commit: ' + dateStart.strftime("%Y-%m-%d") + '"')

        dateStart += delta
    
    os.system("git push origin main")

generate_commit("2025-08-31", "2025-12-31") 

