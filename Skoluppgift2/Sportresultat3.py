# Tottenham spelar mot Liverpool i Champions League.

tottenham_goals = input("Hur många mål gjorde tottenham?: ")
liverpool_goals = input("Hur många mål gjorde liverpool?: ")

vinst_diff_tottenham = int(tottenham_goals) - int(liverpool_goals)
vinst_diff_liverpool = int(liverpool_goals) - int(tottenham_goals)

if tottenham_goals > liverpool_goals:
    print("tottenham vann!")
    print("tottenham vann med", vinst_diff_tottenham, " mål.")
elif tottenham_goals < liverpool_goals:
    print("liverpool vann")
    print("liverpool vann med", vinst_diff_liverpool, " mål")

else: # tottenham_goals == liverpool_goals: (feedback från code review att ändra till else)
    print("Det blev oavgjort")

