MUC_PHAT = 2000
thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]
def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            pass
def xem_dang_muon():
 pass
def tra_thiet_bi(ma_tb, so_ngay_giu):
 pass
if __name__ == "__main__":
 print("Quản lý thiết bị phòng Lab")