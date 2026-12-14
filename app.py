MUC_PHAT = 2000
thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]
def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            
            if tb["nguoi_muon"] is not None:
                return False

            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True

    return False

def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:

        if tb["ma"] == ma_tb:

            if tb["nguoi_muon"] is None:
                return -1

            qua_han = so_ngay_giu - tb["so_ngay"]

            if qua_han > 0:
                tien_phat = qua_han * MUC_PHAT
            else:
                tien_phat = 0

            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0

            return tien_phat

    return -1

if __name__ == "__main__":
 print("Quản lý thiết bị phòng Lab")