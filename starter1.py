
from pathlib import Path
import csv


# ============================================================
# C5：ECサイトの商品検索・在庫管理
# ============================================================

CSV_FILE = Path(__file__).parent / "data" / "sample.csv"


# ============================================================
# 1. 商品データをCSVから読み込む
# ============================================================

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


# ============================================================
# 2. 線形探索（Linear Search）
# ============================================================

def build_linear_index(products):
    return [product["id"] for product in products]


def linear_search(ids, products, product_id):
    for i in range(len(ids)):
        if ids[i] == product_id:
            return products[i]

    return None


def linear_search_count(ids, products, product_id):
    comparisons = 0

    for i in range(len(ids)):
        comparisons += 1

        if ids[i] == product_id:
            return products[i], comparisons

    return None, comparisons


# ============================================================
# 3. 二分探索（Binary Search）
# ============================================================

def build_sorted_index(products):
    sorted_products = sorted(products, key=lambda p: p["id"])

    sorted_ids = [p["id"] for p in sorted_products]

    return sorted_ids, sorted_products


def binary_search(sorted_ids, sorted_products, product_id):
    left = 0
    right = len(sorted_ids) - 1

    while left <= right:
        mid = (left + right) // 2

        if sorted_ids[mid] == product_id:
            return sorted_products[mid]

        elif sorted_ids[mid] < product_id:
            left = mid + 1

        else:
            right = mid - 1

    return None


def binary_search_count(sorted_ids, sorted_products, product_id):
    left = 0
    right = len(sorted_ids) - 1
    comparisons = 0

    while left <= right:
        mid = (left + right) // 2
        comparisons += 1

        if sorted_ids[mid] == product_id:
            return sorted_products[mid], comparisons

        elif sorted_ids[mid] < product_id:
            left = mid + 1

        else:
            right = mid - 1

    return None, comparisons


# ============================================================
# 4. 辞書検索（Dictionary Search）
# ============================================================

def build_dict_index(products):
    products_by_id = {}

    for product in products:
        if product["id"] in products_by_id:
            raise ValueError(
                f"商品ID {product['id']} が重複しています"
            )

        products_by_id[product["id"]] = product

    return products_by_id


def dict_search(products_by_id, product_id):
    return products_by_id.get(product_id)


# ============================================================
# 5. 商品名・カテゴリ・価格範囲による検索
# ============================================================

def search_by_name(products, keyword):
    results = []

    keyword = keyword.lower()

    for product in products:
        if keyword in product["name"].lower():
            results.append(product)

    return results


def search_by_category(products, category):
    results = []

    for product in products:
        if product["category"].lower() == category.lower():
            results.append(product)

    return results


def search_by_price_range(products, min_price, max_price):
    results = []

    for product in products:
        if min_price <= product["price"] <= max_price:
            results.append(product)

    return results


# ============================================================
# 6. 在庫管理（Inventory Management）
# ============================================================

def get_stock(products_by_id, product_id):
    product = products_by_id.get(product_id)

    if product is None:
        return None

    return product["stock"]


def purchase(products_by_id, product_id, quantity):
    product = products_by_id.get(product_id)

    if product is None or quantity <= 0:
        return False

    if product["stock"] < quantity:
        return False

    product["stock"] -= quantity

    return True


def restock(products_by_id, product_id, quantity):
    product = products_by_id.get(product_id)

    if product is None or quantity <= 0:
        return False

    product["stock"] += quantity

    return True


def purchase_multiple(products_by_id, orders):
    # 先にすべての商品の在庫を確認する
    for product_id, quantity in orders.items():

        product = products_by_id.get(product_id)

        if product is None or quantity <= 0:
            return False

        if product["stock"] < quantity:
            return False

    # すべて購入できる場合だけ在庫を減らす
    for product_id, quantity in orders.items():
        products_by_id[product_id]["stock"] -= quantity

    return True


# ============================================================
# 7. メイン処理
# ============================================================

print("=== C5: ECサイトの商品検索・在庫管理 ===")

products = load_products(CSV_FILE)

print("商品数:", len(products))


# 索引を作成
linear_ids = build_linear_index(products)

sorted_ids, sorted_products = build_sorted_index(products)

products_by_id = build_dict_index(products)


# ============================================================
# 商品一覧
# ============================================================

print("\n--- 商品一覧 ---")

for product in products:
    print(
        f"ID: {product['id']}, "
        f"商品名: {product['name']}, "
        f"カテゴリー: {product['category']}, "
        f"価格: {product['price']}円, "
        f"在庫: {product['stock']}"
    )


# ============================================================
# 8. 商品IDによる検索テスト
# ============================================================

product_id = 1007

print("\n--- 線形探索 ---")

result = linear_search(linear_ids, products, product_id)
print("検索結果:", result)


print("\n--- 二分探索 ---")

result = binary_search(
    sorted_ids, sorted_products, product_id
)
print("検索結果:", result)


print("\n--- 辞書検索 ---")

result = dict_search(products_by_id, product_id)
print("検索結果:", result)


# ============================================================
# 9. 比較回数のテスト
# ============================================================

print("\n--- 比較回数の比較 ---")

linear_result, linear_count = linear_search_count(
    linear_ids, products, product_id
)

binary_result, binary_count = binary_search_count(
    sorted_ids, sorted_products, product_id
)

print("線形探索の比較回数:", linear_count)
print("二分探索の比較回数:", binary_count)


# ============================================================
# 10. 商品名で検索
# ============================================================

print("\n--- 商品名検索 ---")

results = search_by_name(products, "pen")

for product in results:
    print(product)


# ============================================================
# 11. カテゴリで検索
# ============================================================

print("\n--- カテゴリ検索 ---")

results = search_by_category(products, "Stationery")

for product in results:
    print(product)


# ============================================================
# 12. 価格範囲で検索
# ============================================================

print("\n--- 価格範囲検索 ---")

results = search_by_price_range(products, 100, 1000)

for product in results:
    print(product)


# ============================================================
# 13. 在庫確認
# ============================================================

print("\n--- C5：在庫確認 ---")

product_id = 1007

stock = get_stock(products_by_id, product_id)

print(f"商品ID {product_id} の現在の在庫: {stock}")


# ============================================================
# 14. 商品を購入
# ============================================================

print("\n--- C5：商品購入 ---")

ok = purchase(products_by_id, product_id, 3)

print("3個購入:", "成功" if ok else "在庫不足")

print("購入後の在庫:", get_stock(products_by_id, product_id))


ok = purchase(products_by_id, product_id, 100)

print("100個購入:", "成功" if ok else "在庫不足")

print("現在の在庫:", get_stock(products_by_id, product_id))


# ============================================================
# 15. 商品を入荷
# ============================================================

print("\n--- C5：商品入荷 ---")

restock(products_by_id, product_id, 10)

print("10個入荷後の在庫:", get_stock(products_by_id, product_id))


# ============================================================
# 16. 複数の商品をまとめて購入
# ============================================================

print("\n--- Advanced E：複数商品の購入 ---")

orders = {
    1007: 2,
    1002: 3,
    1013: 1
}

print("\n購入前の在庫:")

for pid in orders:
    print(f"商品ID {pid}:", get_stock(products_by_id, pid))


ok = purchase_multiple(products_by_id, orders)

print("\nまとめて購入:", "成功" if ok else "在庫不足")


print("\n購入後の在庫:")

for pid in orders:
    print(f"商品ID {pid}:", get_stock(products_by_id, pid))


# ============================================================
# 17. 在庫0の商品を購入するテスト
# ============================================================

print("\n--- 在庫0の商品を購入 ---")

for pid in [1010, 1016, 1019]:

    ok = purchase(products_by_id, pid, 1)

    print(
        f"商品ID {pid}:",
        "購入成功" if ok else "在庫不足"
    )

    print("現在の在庫:", get_stock(products_by_id, pid))


# ============================================================
# 完了
# ============================================================

print("\n=== C5 Complete ===")
