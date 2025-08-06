class Job:
    def __init__(self, job_id, start, end, profit):
        self.job_id = job_id      # Nama atau ID pekerjaan
        self.start = start        # Waktu mulai (dalam jam / satuan waktu)
        self.end = end            # Waktu selesai
        self.profit = profit      # Keuntungan dari pekerjaan

    def __repr__(self):
        return f"Job({self.job_id}, {self.start}, {self.end}, {self.profit})"
