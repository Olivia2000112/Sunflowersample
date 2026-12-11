
from pathlib import Path
import csv
import inventory


# ------------------------------------------------------------
# C5：ECサイトの商品検索・在庫管理
# ------------------------------------------------------------

# CSVファイルの場所
CSV_FILE = Path(__file__).parent / "data" / "sample.csv"


# ------------------------------------------------------------
# 商品データをCSVから読み込む
# ------------------------------------------------------------

def load_products(filename):
    products = []

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            product = {
                "id": int(row["id"]),
                "name": row["name"],
                "category": row["category"],
                "price": int(row["price"]),
                "stock": int(row["stock"])
            }

            products.append(product)

    return products


# ------------------------------------------------------------
# 商品データの読み込み
# ------------------------------------------------------------

print("=== C5: ECサイトの商品検索・在庫管理 ===")

products = load_products(CSV_FILE)

print("商品数:", len(products))


# 商品IDをキーにした辞書を作る
products_by_id = {
    product["id"]: product
    for product in products
}


# ------------------------------------------------------------
# 商品一覧を表示
# ------------------------------------------------------------

print("\n--- 商品一覧 ---")

for product in products:
    print(
        f"ID: {product['id']}, "
        f"商品名: {product['name']}, "
        f"カテゴリー: {product['category']}, "
        f"価格: {product['price']}円, "
        f"在庫: {product['stock']}"
    )


# ------------------------------------------------------------
# C5：在庫確認
# ------------------------------------------------------------

print("\n--- C5：在庫確認 ---")

product_id = 1007

stock = inventory.get_stock(products_by_id, product_id)

print(f"商品ID {product_id} の現在の在庫: {stock}")


# ------------------------------------------------------------
# C5：商品を購入
# ------------------------------------------------------------

print("\n--- C5：商品購入 ---")

# 3個購入
ok = inventory.purchase(products_by_id, product_id, 3)

print("3個購入:", "成功" if ok else "在庫不足")

print(
    "購入後の在庫:",
    inventory.get_stock(products_by_id, product_id)
)


# 100個購入（在庫不足のテスト）
ok = inventory.purchase(products_by_id, product_id, 100)

print("100個購入:", "成功" if ok else "在庫不足")

print(
    "現在の在庫:",
    inventory.get_stock(products_by_id, product_id)
)


# ------------------------------------------------------------
# C5：商品を入荷
# ------------------------------------------------------------

print("\n--- C5：商品入荷 ---")

inventory.restock(products_by_id, product_id, 10)

print(
    "10個入荷後の在庫:",
    inventory.get_stock(products_by_id, product_id)
)


# ------------------------------------------------------------
# Advanced E：複数の商品をまとめて購入
# ------------------------------------------------------------

print("\n--- Advanced E：複数商品の購入 ---")

orders = {
    1007: 2,  # Notebook 2個
    1002: 3,  # Ballpoint Pen 3個
    1013: 1   # Headphones 1個
}

print("\n購入前の在庫:")

for pid in orders:
    print(
        f"商品ID {pid}:",
        inventory.get_stock(products_by_id, pid)
    )


# 複数の商品をまとめて購入
ok = inventory.purchase_multiple(products_by_id, orders)

print("\nまとめて購入:", "成功" if ok else "在庫不足")


print("\n購入後の在庫:")

for pid in orders:
    print(
        f"商品ID {pid}:",
        inventory.get_stock(products_by_id, pid)
    )


# ------------------------------------------------------------
# 在庫が0の商品を購入するテスト
# ------------------------------------------------------------

print("\n--- 在庫0の商品を購入 ---")

for pid in [1010, 1016, 1019]:

    ok = inventory.purchase(products_by_id, pid, 1)

    print(
        f"商品ID {pid}:",
        "購入成功" if ok else "在庫不足"
    )

    print(
        "現在の在庫:",
        inventory.get_stock(products_by_id, pid)
    )


# ------------------------------------------------------------
# 完了
# ------------------------------------------------------------

print("\n=== C5 Complete ===")
