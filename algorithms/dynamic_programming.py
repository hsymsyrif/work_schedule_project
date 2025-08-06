from models.job import Job
from bisect import bisect_right

def find_last_non_conflict(jobs, index):
    low, high = 0, index - 1
    while low <= high:
        mid = (low + high) // 2
        if jobs[mid].end <= jobs[index].start:
            if jobs[mid + 1].end <= jobs[index].start:
                low = mid + 1
            else:
                return mid
        else:
            high = mid - 1
    return -1

def job_scheduling_dp(jobs):
    n = len(jobs)
    if n == 0:
        return 0, []

    dp = [0] * n
    selected = [[] for _ in range(n)]

    dp[0] = jobs[0].profit
    selected[0] = [jobs[0]]

    for i in range(1, n):
        incl_profit = jobs[i].profit
        l = find_last_non_conflict(jobs, i)
        if l != -1:
            incl_profit += dp[l]

        if incl_profit > dp[i - 1]:
            dp[i] = incl_profit
            selected[i] = selected[l] + [jobs[i]] if l != -1 else [jobs[i]]
        else:
            dp[i] = dp[i - 1]
            selected[i] = selected[i - 1]

    return dp[-1], selected[-1]
