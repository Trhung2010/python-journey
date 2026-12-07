"""Bài 4: tạo lớp DienThoai, hai đối tượng và hiển thị thông tin."""


class DienThoai:
    """Mô tả một chiếc điện thoại với dữ liệu cơ bản được kiểm tra hợp lệ."""

    def __init__(
        self,
        ma_may: str,
        ten_may: str,
        hang_san_xuat: str,
        dung_luong_pin: int,
        gia_ban: int,
    ) -> None:
        # Kiểm tra dữ liệu ngay khi khởi tạo để tránh tạo đối tượng sai trạng thái.
        if not ma_may.strip() or not ten_may.strip() or not hang_san_xuat.strip():
            raise ValueError("Mã máy, tên máy và hãng sản xuất không được rỗng")
        if dung_luong_pin <= 0:
            raise ValueError("Dung lượng pin phải lớn hơn 0")
        if gia_ban < 0:
            raise ValueError("Giá bán không được âm")

        self.ma_may = ma_may
        self.ten_may = ten_may
        self.hang_san_xuat = hang_san_xuat
        self.dung_luong_pin = dung_luong_pin
        self.gia_ban = gia_ban

    def thongtindienthoai(self) -> str:
        """Trả về chuỗi chứa đủ 5 thông tin, không tự gọi print() bên trong."""
        return (
            f"{self.ma_may} | {self.ten_may} | {self.hang_san_xuat} | "
            f"{self.dung_luong_pin} mAh | {self.gia_ban} VND"
        )


if __name__ == "__main__":
    dt01 = DienThoai("DT01", "iPhone 15 Pro", "Apple", 3274, 28_990_000)
    dt02 = DienThoai("DT02", "Galaxy S24 Ultra", "Samsung", 5000, 29_990_000)
    print(dt01.thongtindienthoai())
    print(dt02.thongtindienthoai())
