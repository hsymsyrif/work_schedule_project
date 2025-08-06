from data.jobs_data import get_sample_jobs
from algorithms.merge_sort import merge_sort_jobs
from algorithms.dynamic_programming import job_scheduling_dp
from utils.printer import print_job_list

def main():
    jobs = get_sample_jobs()
    print_job_list("Daftar Pekerjaan (Sebelum Sort)", jobs)

    sorted_jobs = merge_sort_jobs(jobs)
    print_job_list("Daftar Pekerjaan (Setelah Sort by End Time)", sorted_jobs)

    max_profit, selected_jobs = job_scheduling_dp(sorted_jobs)
    print(f"\n✅ Hasil Penjadwalan Optimal (Dynamic Programming)")
    print(f"Total Profit Maksimal: {max_profit}")
    print_job_list("Pekerjaan yang Terpilih", selected_jobs)

if __name__ == "__main__":
    main()
