def print_job_list(title, jobs):
    print(f"\n📋 {title}")
    print("=" * 60)
    print(f"{'No':<3} {'Nama Pekerjaan':<25} {'Start':>5} {'End':>5} {'Profit':>8}")
    print("-" * 60)
    for i, job in enumerate(jobs, start=1):
        print(f"{i:<3} {job.job_id:<25} {job.start:>5} {job.end:>5} {job.profit:>8}")
    print("-" * 60)
