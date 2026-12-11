
from pathlib import Path
import csv
import inventory
import sorting


# ============================================================
# C5: ECサイトの商品検索・在庫管理・ソート
# ============================================================

CSV_FILE = Path(__file__).parent / "data" / "sample.csv"


# ------------------------------------------------------------
# 1. 商品データをCSVから読み込む
# ------------------------------------------------------------

def load_products(filename):
    products = []

    with open(filename, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            products.append({
                "id": int(row["id"]),
                "name": row["name"],
                "category": row["category"],
                "price": int(row["price"]),
                "stock": int(row["stock"])
            })

    return products


# ------------------------------------------------------------
# 2. 商品一覧を表示する
# ------------------------------------------------------------

def display_products(items):
    if not items:
        print("該当する商品はありません。")
        return

    print(f"{'ID':<8}{'Name':<22}{'Category':<16}{'Price':>10}{'Stock':>8}")

    for p in items:
        print(
            f"{p['id']:<8}"
            f"{p['name']:<22}"
            f"{p['category']:<16}"
            f"{p['price']:>10}"
            f"{p['stock']:>8}"
        )


# ------------------------------------------------------------
# 3. 線形探索（Linear Search）
# ------------------------------------------------------------

def build_linear_index(products):
    return [product["id"] for product in products]


def linear_search(ids, products, product_id):
    for i, current_id in enumerate(ids):
        if current_id == product_id:
            return products[i]

    return None


def linear_search_count(ids, products, product_id):
    comparisons = 0

    for i, current_id in enumerate(ids):
        comparisons += 1

        if current_id == product_id:
            return products[i], comparisons

    return None, comparisons


# ------------------------------------------------------------
# 4. 二分探索（Binary Search）
# ------------------------------------------------------------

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


# ------------------------------------------------------------
# 5. 辞書検索（Dictionary Search）
# ------------------------------------------------------------

def build_dict_index(products):
    products_by_id = {}

    for product in products:
        product_id = product["id"]

        if product_id in products_by_id:
            raise ValueError(f"商品ID {product_id} が重複しています")

        products_by_id[product_id] = product

    return products_by_id


def dict_search(products_by_id, product_id):
    return products_by_id.get(product_id)


# ------------------------------------------------------------
# 6. 商品名・カテゴリ・価格範囲による検索
# ------------------------------------------------------------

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


# ------------------------------------------------------------
# 7. メイン処理
# ------------------------------------------------------------

def main():

    products = load_products(CSV_FILE)

    products_by_id = build_dict_index(products)

    print("=" * 70)
    print("C5: ECサイトの商品検索・在庫管理・ソート")
    print("=" * 70)

    print("商品数:", len(products))

    # 商品一覧
    print("\n--- 商品一覧 ---")
    display_products(products)

    # --------------------------------------------------------
    # 商品ID検索
    # --------------------------------------------------------

    product_id = 1007

    linear_ids = build_linear_index(products)

    sorted_ids, sorted_products = build_sorted_index(products)

    print("\n--- 線形探索 ---")
    result = linear_search(linear_ids, products, product_id)
    print("検索結果:", result)

    print("\n--- 二分探索 ---")
    result = binary_search(sorted_ids, sorted_products, product_id)
    print("検索結果:", result)

    print("\n--- 辞書検索 ---")
    result = dict_search(products_by_id, product_id)
    print("検索結果:", result)

    # 比較回数
    print("\n--- 比較回数の比較 ---")

    _, linear_count = linear_search_count(
        linear_ids, products, product_id
    )

    _, binary_count = binary_search_count(
        sorted_ids, sorted_products, product_id
    )

    print("線形探索の比較回数:", linear_count)
    print("二分探索の比較回数:", binary_count)

    # --------------------------------------------------------
    # 商品名・カテゴリ・価格検索
    # --------------------------------------------------------

    print("\n--- 商品名検索 (pen) ---")
    display_products(search_by_name(products, "pen"))

    print("\n--- カテゴリ検索 (Stationery) ---")
    display_products(search_by_category(products, "Stationery"))

    print("\n--- 価格範囲検索 (100円～1000円) ---")
    display_products(search_by_price_range(products, 100, 1000))

    # --------------------------------------------------------
    # 在庫管理
    # --------------------------------------------------------

    print("\n--- 在庫確認 ---")

    print(
        f"商品ID {product_id} の現在の在庫:",
        inventory.get_stock(products_by_id, product_id)
    )

    print("\n--- 商品購入 ---")

    ok = inventory.purchase(products_by_id, product_id, 3)

    print("3個購入:", "成功" if ok else "在庫不足")

    print(
        "購入後の在庫:",
        inventory.get_stock(products_by_id, product_id)
    )

    ok = inventory.purchase(products_by_id, product_id, 100)

    print("100個購入:", "成功" if ok else "在庫不足")

    print(
        "現在の在庫:",
        inventory.get_stock(products_by_id, product_id)
    )

    # 商品入荷
    print("\n--- 商品入荷 ---")

    inventory.restock(products_by_id, product_id, 10)

    print(
        "10個入荷後の在庫:",
        inventory.get_stock(products_by_id, product_id)
    )

    # 複数商品の購入
    print("\n--- 複数商品の購入 ---")

    orders = {
        1007: 2,
        1002: 3,
        1013: 1
    }

    print("購入前の在庫:")

    for pid in orders:
        print(
            f"商品ID {pid}:",
            inventory.get_stock(products_by_id, pid)
        )

    ok = inventory.purchase_multiple(products_by_id, orders)

    print("まとめて購入:", "成功" if ok else "在庫不足")

    print("購入後の在庫:")

    for pid in orders:
        print(
            f"商品ID {pid}:",
            inventory.get_stock(products_by_id, pid)
        )

    # 在庫0の商品を購入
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

    # --------------------------------------------------------
    # 価格ソート
    # --------------------------------------------------------

    print("\n--- 価格の昇順（安い順） ---")
    display_products(sorting.sort_by_price(products))

    print("\n--- 価格の降順（高い順） ---")
    display_products(
        sorting.sort_by_price(products, descending=True)
    )

    print("\n--- 挿入ソート ---")
    display_products(sorting.sort_by_price_insertion(products))

    print("\n--- バブルソート ---")
    display_products(sorting.sort_by_price_bubble(products))

    print("\n--- 選択ソート ---")
    display_products(sorting.sort_by_price_selection(products))

    # ソート時間の比較
    sorting.compare_sort_time(products)

    # 商品数ごとの比較
    sorting.compare_product_counts(
        lambda n, seed=3: products[:n]
    )

    # 安定ソートの確認
    sorting.demonstrate_stable_sort(products)

    # 昇順・降順の確認
    sorting.check_sort_directions(products)

    print("\n" + "=" * 70)
    print("C5 COMPLETE")
    print("=" * 70)


# ------------------------------------------------------------
# 8. Benchmark 実行
# ------------------------------------------------------------

def run_benchmarks():

    print("\n" + "=" * 70)
    print("BENCHMARK MENU")
    print("=" * 70)

    print("1. TODO 7～12 のベンチマーク")
    print("2. 全ベンチマーク（時間がかかります）")
    print("0. スキップ")

    choice = input("\n実行する番号を選んでください: ").strip()

    if choice == "0":
        print("Benchmarkをスキップしました。")
        return

    if choice not in ("1", "2"):
        print("無効な選択です。")
        return

    try:
        import benchmark

        if choice == "1":
            print("\nTODO 7～12 を実行します...")
            benchmark.run_todo7_12()

        elif choice == "2":
            print("\n全ベンチマークを実行します...")
            benchmark.run_benchmark()
            benchmark.run_todo7_12()

        print("\nBENCHMARK COMPLETE")

    except ModuleNotFoundError as error:
        print("\nBenchmarkを実行できませんでした。")
        print("不足しているモジュール:", error.name)
        print("search.py、products.py、matplotlib などを確認してください。")

    except Exception as error:
        print("\nBenchmarkでエラーが発生しました:")
        print(type(error).__name__, error)


# ------------------------------------------------------------
# 9. Program entry point
# ------------------------------------------------------------

if __name__ == "__main__":
    main()
    run_benchmarks()
