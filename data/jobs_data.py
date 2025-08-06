from models.job import Job

def get_sample_jobs():
    return [
        Job("Admin Shift Pagi",     1,  4,  20),
        Job("Customer Service",     3,  5,  10),
        Job("Security Shift Pagi",  0,  6, 100),
        Job("Staff Gudang Siang",   5,  7,  70),
        Job("Operator Produksi",    3,  9,  60),
        Job("IT Support",           5,  9,  80),
        Job("Kurir Sore",           6, 10,  30),
        Job("Kasir Malam",          8, 11,  50),
        Job("Cleaning Service",     8, 12,  40),
        Job("Supervisor",           2, 13,  20),
        Job("Admin Shift Malam",   12, 14,  90),
        Job("HRD",                 13, 16,  30),
    ]
