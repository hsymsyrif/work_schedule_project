from models.job import Job

def merge_sort_jobs(jobs):
    if len(jobs) <= 1:
        return jobs

    mid = len(jobs) // 2
    left = merge_sort_jobs(jobs[:mid])
    right = merge_sort_jobs(jobs[mid:])

    return merge(left, right)

def merge(left, right):
    sorted_jobs = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i].end <= right[j].end:
            sorted_jobs.append(left[i])
            i += 1
        else:
            sorted_jobs.append(right[j])
            j += 1

    sorted_jobs.extend(left[i:])
    sorted_jobs.extend(right[j:])
    return sorted_jobs
