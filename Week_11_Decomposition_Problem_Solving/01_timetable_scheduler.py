"""
TASK: 01 Timetable Scheduler

# Timetable Scheduler
User enters lessons; program arranges them into a weekly timetable grid.

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
periods = ["Period 1", "Period 2", "Period 3",
           "Period 4", "Period 5", "Period 6"]

timetable = []
for i in days:
    timetable.append(["Free"] * 6)

def addlesson():
    lesson = input("Enter the lesson name: ")
    for i in range(5):
        for j in range(6):
            if timetable[i][j] == "Free":
                timetable[i][j] = lesson
                return
    print("timetable is full")


def showtimetable():
    for i in range(5):
        print("\n", days[i], ":")
        for j in range(6):
            print("Period", period + 1, "=",
                  timetable[i][j])



print("timetable")
print("1 = add a lesson")
print("2 = display timetable")
print("3 = end")
choice = input("choose an option: ")
    if choice == "1":
        addlesson()
    elif choice == "2":
        showtimetable()
    else:
        print("done")
