ls=list(map(int,input("Nhap danh sach cac phan tu cach nhau bang dau cach: ").split()))
x=int(input("Nhap phan tu can loai bo: "))
ls=[i for i in ls if i!=x]
print(f"Danh sach sau khi loai bo: {ls}")