# C5 ECサイト：TODO 1–12 統合版
# TODO 1–6: チームメンバーのコード / TODO 7–12: 自分のコード
# 注意：N=100000, Q=10000 の線形探索は長時間かかることがあります。


import time
import random
import csv
import tracemalloc
import matplotlib.pyplot as plt
import sorting

import products as product_data
import search


# ==========================================
# Experiment settings (TODO 1 and TODO 6)
# ==========================================

N_VALUES = [100, 1000, 10000, 100000]
Q_VALUES = [1, 10000]

SEED = 2026
REPEATS = 5  # TODO 1–6: 各条件を5回測定


# ==========================================
# Measure search time
# ==========================================

def measure_search(search_function, queries):
    """同じ検索条件で5回測定し、平均と中央値を返す。"""
    import statistics
    times = []
    first_results = None
    for repeat in range(REPEATS):
        start = time.perf_counter()
        results = [search_function(product_id) for product_id in queries]
        times.append(time.perf_counter() - start)
        if first_results is None:
            first_results = results
        else:
            assert results == first_results, "Repeated search results differ"
    return statistics.mean(times), first_results, statistics.median(times)


def measure_build(build_function):
    """インデックス構築を5回測定し、平均・中央値と構築結果を返す。"""
    import statistics
    times = []
    index = None
    for _ in range(REPEATS):
        start = time.perf_counter()
        index = build_function()
        times.append(time.perf_counter() - start)
    return index, statistics.mean(times), statistics.median(times)


# ==========================================
# Main benchmark
# ==========================================

def run_benchmark():

    rng = random.Random(SEED)

    for n in N_VALUES:

        print("\n" + "=" * 65)
        print(f"Number of products N = {n:,}")
        print("=" * 65)

        # Generate product data
        products = product_data.generate_products(n, seed=SEED)

        # ----------------------------------
        # Build indexes and measure time
        # ----------------------------------

        linear_ids, linear_build_time, linear_build_median = measure_build(
            lambda: search.build_linear_index(products)
        )
        (sorted_ids, sorted_products), binary_build_time, binary_build_median = measure_build(
            lambda: search.build_sorted_index(products)
        )
        products_dict, dict_build_time, dict_build_median = measure_build(
            lambda: search.build_dict_index(products)
        )

        print(f"\nIndex construction time ({REPEATS}-run average / median):")
        print(f"Linear index:     {linear_build_time:.8f} / {linear_build_median:.8f} seconds")
        print(f"Binary index:     {binary_build_time:.8f} / {binary_build_median:.8f} seconds")
        print(f"Dictionary index: {dict_build_time:.8f} / {dict_build_median:.8f} seconds")

        # ----------------------------------
        # Prepare search queries
        # ----------------------------------

        existing_ids = [
            product["id"] for product in products
        ]

        successful_queries = [
            rng.choice(existing_ids) for _ in range(max(Q_VALUES))
        ]

        unsuccessful_queries = [
            2 * n + rng.randint(1, 2 * n)
            for _ in range(max(Q_VALUES))
        ]

        # ----------------------------------
        # Test different search counts
        # TODO 2, 3, 4, 5, 6
        # ----------------------------------

        for q in Q_VALUES:

            print("\n" + "-" * 65)
            print(f"Number of searches Q = {q:,}")
            print("-" * 65)

            test_cases = {
                "Successful searches": successful_queries[:q],
                "Unsuccessful searches": unsuccessful_queries[:q]
            }

            for case_name, queries in test_cases.items():

                print(f"\n{case_name}:")
                print(f"Measuring {REPEATS} runs; large linear searches may take several minutes...", flush=True)

                # Linear search
                linear_time, linear_results, linear_median = measure_search(
                    lambda product_id: search.linear_search(
                        linear_ids, products, product_id
                    ),
                    queries
                )

                # Binary search
                binary_time, binary_results, binary_median = measure_search(
                    lambda product_id: search.binary_search(
                        sorted_ids, sorted_products, product_id
                    ),
                    queries
                )

                # Dictionary search
                dict_time, dict_results, dict_median = measure_search(
                    lambda product_id: search.dict_search(
                        products_dict, product_id
                    ),
                    queries
                )

                # ----------------------------------
                # Check search results
                # ----------------------------------

                assert linear_results == binary_results
                assert linear_results == dict_results

                print(f"\nSearch time ({REPEATS}-run average / median):")
                print(f"Linear search:     {linear_time:.8f} / {linear_median:.8f} seconds")
                print(f"Binary search:     {binary_time:.8f} / {binary_median:.8f} seconds")
                print(f"Dictionary search: {dict_time:.8f} / {dict_median:.8f} seconds")

                print("Result check: PASS")

                # ----------------------------------
                # Total time including preprocessing
                # TODO 6
                # ----------------------------------

                linear_total = linear_build_time + linear_time
                binary_total = binary_build_time + binary_time
                dict_total = dict_build_time + dict_time

                print("\nTotal time including preprocessing (sum of 5-run averages):")
                print(f"Linear total:     {linear_total:.8f} seconds")
                print(f"Binary total:     {binary_total:.8f} seconds")
                print(f"Dictionary total: {dict_total:.8f} seconds")


# ==========================================
# Program entry point
# ==========================================

def run_todo7_12():
    N = 10_000      # 商品数
    Q = 200         # 検索回数

    # 商品データと検索キーの生成時間は、測定に含めない
    products = product_data.generate_products(N, seed=2026)
    rng = random.Random(1)
    # 半分は存在する商品ID、半分は存在しない可能性のあるID（1〜2N の範囲）
    keys = [rng.choice(products)["id"] for _ in range(Q // 2)] + \
           [rng.randrange(1, 2 * N + 1) for _ in range(Q - Q // 2)]

    # 前処理の時間
    start = time.perf_counter()
    ids = search.build_linear_index(products)
    linear_build = time.perf_counter() - start

    start = time.perf_counter()
    sorted_ids, sorted_products = search.build_sorted_index(products)
    sorted_build = time.perf_counter() - start

    start = time.perf_counter()
    products_by_id = search.build_dict_index(products)
    dict_build = time.perf_counter() - start

    # 検索の時間（Q 回の合計）
    start = time.perf_counter()
    linear_results = [search.linear_search(ids, products, k) for k in keys]
    linear_time = time.perf_counter() - start

    start = time.perf_counter()
    binary_results = [search.binary_search(sorted_ids, sorted_products, k) for k in keys]
    binary_time = time.perf_counter() - start

    start = time.perf_counter()
    dict_results = [search.dict_search(products_by_id, k) for k in keys]
    dict_time = time.perf_counter() - start

    print(f"N = {N:,}, Q = {Q}（1回だけの測定例）")
    print(f"  線形探索：前処理 {linear_build:.6f} 秒、検索 {linear_time:.6f} 秒")
    print(f"  二分探索：前処理 {sorted_build:.6f} 秒、検索 {binary_time:.6f} 秒")
    print(f"  辞書検索：前処理 {dict_build:.6f} 秒、検索 {dict_time:.6f} 秒")
    print("  3方式の結果が一致:", linear_results == binary_results == dict_results)
    print("  検索成功の回数:", sum(r is not None for r in dict_results), "/", Q)

    
    # TODO 7: ソート時間を測定する
    print("\n=== TODO 7: ソート時間 ===")

    start = time.perf_counter()

    sorted_by_price = sorted(
        products,
        key=lambda p: (p["price"], p["id"])
    )

    sorting_time = time.perf_counter() - start

    print(f"Python sorted(): {sorting_time:.6f} 秒")
    # TODO 7: Insertion Sort の時間を測定する
    start = time.perf_counter()

    insertion_result = sorting.sort_by_price_insertion(products)

    insertion_time = time.perf_counter() - start

    print(f"Insertion Sort: {insertion_time:.6f} 秒")

    # 結果が一致するか確認
    print("ソート結果が一致:",
        sorted_by_price == insertion_result)

    
    # TODO 7: ソート時間を5回測定する
    print("\n=== TODO 7: 5回の繰り返し測定 ===")

    sorted_times = []
    insertion_times = []

    for i in range(5):
        # Python sorted
        start = time.perf_counter()
        sorted_result = sorting.sort_by_price(products)
        sorted_times.append(time.perf_counter() - start)

        # Insertion Sort
        start = time.perf_counter()
        insertion_result = sorting.sort_by_price_insertion(products)
        insertion_times.append(time.perf_counter() - start)

    sorted_average = sum(sorted_times) / 5
    insertion_average = sum(insertion_times) / 5

    print(f"Python sorted 平均: {sorted_average:.6f} 秒")
    print(f"Insertion Sort 平均: {insertion_average:.6f} 秒")
    print("ソート結果が一致:", sorted_result == insertion_result)


    # TODO 8: 辞書構築時間を測定する
    print("\n=== TODO 8: 辞書構築時間 ===")

    start = time.perf_counter()

    dict_index = search.build_dict_index(products)

    dict_build_time = time.perf_counter() - start

    print(f"辞書構築時間: {dict_build_time:.6f} 秒")
    print(f"登録商品数: {len(dict_index)}")


    # TODO 8: 辞書構築時間を5回測定する
    print("\n=== TODO 8: 5回の繰り返し測定 ===")

    dict_build_times = []

    for i in range(5):
        start = time.perf_counter()
        repeated_dict = search.build_dict_index(products)
        elapsed = time.perf_counter() - start
        dict_build_times.append(elapsed)

    dict_build_average = sum(dict_build_times) / 5

    print(f"5回の測定結果: {[round(t, 6) for t in dict_build_times]}")
    print(f"辞書構築の平均時間: {dict_build_average:.6f} 秒")
    print(f"登録商品数: {len(repeated_dict)}")


    
    # TODO 9: 在庫更新時間を測定する
    print("\n=== TODO 9: 在庫更新時間 ===")

    update_keys = [p["id"] for p in products[:200]]

    # 元の在庫数を保存
    original_stocks = {
        p["id"]: p["stock"] for p in products
    }

    # Linear Search + Stock Update
    start = time.perf_counter()
    for key in update_keys:
        product = search.linear_search(ids, products, key)
        product["stock"] += 1
    linear_update_time = time.perf_counter() - start

    # 在庫を元に戻す
    for p in products:
        p["stock"] = original_stocks[p["id"]]

    # Binary Search + Stock Update
    start = time.perf_counter()
    for key in update_keys:
        product = search.binary_search(
            sorted_ids, sorted_products, key
        )
        product["stock"] += 1
    binary_update_time = time.perf_counter() - start

    # 在庫を元に戻す
    for p in products:
        p["stock"] = original_stocks[p["id"]]

    # Dictionary Search + Stock Update
    start = time.perf_counter()
    for key in update_keys:
        product = search.dict_search(products_by_id, key)
        product["stock"] += 1
    dict_update_time = time.perf_counter() - start

    # 最後に在庫を元に戻す
    for p in products:
        p["stock"] = original_stocks[p["id"]]

    print(f"Linear Update: {linear_update_time:.6f} 秒")
    print(f"Binary Update: {binary_update_time:.6f} 秒")
    print(f"Dictionary Update: {dict_update_time:.6f} 秒")


    # TODO 9: 在庫更新時間を5回測定する
    print("\n=== TODO 9: 5回の繰り返し測定 ===")

    update_results = {}

    for method_name, search_function in [
        ("Linear", lambda k: search.linear_search(ids, products, k)),
        ("Binary", lambda k: search.binary_search(
            sorted_ids, sorted_products, k)),
        ("Dictionary", lambda k: search.dict_search(products_by_id, k))
    ]:
        times = []

        for i in range(5):
            # 各測定の前に在庫を元に戻す
            for p in products:
                p["stock"] = original_stocks[p["id"]]

            start = time.perf_counter()

            for key in update_keys:
                product = search_function(key)
                product["stock"] += 1

            elapsed = time.perf_counter() - start
            times.append(elapsed)

        average = sum(times) / 5
        update_results[method_name] = average

        print(f"{method_name}:")
        print(f"  5回の測定結果: {[round(t, 6) for t in times]}")
        print(f"  平均時間: {average:.6f} 秒")

    # 測定後も在庫を元に戻す
    for p in products:
        p["stock"] = original_stocks[p["id"]]




    # TODO 10: メモリ使用量を測定する
    print("\n=== TODO 10: メモリ使用量 ===")

    # Linear Index
    tracemalloc.start()
    linear_memory_index = search.build_linear_index(products)
    linear_current, linear_peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # Binary Index
    tracemalloc.start()
    binary_memory_ids, binary_memory_products = search.build_sorted_index(products)
    binary_current, binary_peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # Dictionary Index
    tracemalloc.start()
    dict_memory_index = search.build_dict_index(products)
    dict_current, dict_peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"Linear Peak Memory: {linear_peak / 1024:.2f} KB")
    print(f"Binary Peak Memory: {binary_peak / 1024:.2f} KB")
    print(f"Dictionary Peak Memory: {dict_peak / 1024:.2f} KB")


    # TODO 10: メモリ使用量を5回測定する
    print("\n=== TODO 10: 5回の繰り返し測定 ===")

    memory_results = {}

    for method_name, build_function in [
        ("Linear", lambda: search.build_linear_index(products)),
        ("Binary", lambda: search.build_sorted_index(products)),
        ("Dictionary", lambda: search.build_dict_index(products))
    ]:
        peaks = []

        for i in range(5):
            tracemalloc.start()

            index_result = build_function()

            current, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            peaks.append(peak / 1024)

        average_peak = sum(peaks) / 5
        memory_results[method_name] = average_peak

        print(f"{method_name}:")
        print(f"  5回の測定結果: {[round(p, 2) for p in peaks]} KB")
        print(f"  平均ピークメモリ: {average_peak:.2f} KB")


    # 追加実験: 検索時間を5回測定する
    print("\n=== 追加実験: 5回の繰り返し測定 ===")

    repeat_count = 5
    repeat_results = []

    for method_name, search_function in [
        ("Linear", lambda k: search.linear_search(ids, products, k)),
        ("Binary", lambda k: search.binary_search(
            sorted_ids, sorted_products, k)),
        ("Dictionary", lambda k: search.dict_search(products_by_id, k))
    ]:
        times = []

        for i in range(repeat_count):
            start = time.perf_counter()

            for key in keys:
                search_function(key)

            elapsed = time.perf_counter() - start
            times.append(elapsed)

        average_time = sum(times) / repeat_count

        print(f"{method_name}:")
        print(f"  5回の測定結果: {[round(t, 6) for t in times]}")
        print(f"  平均時間: {average_time:.6f} 秒")

        repeat_results.append([method_name, average_time])

    # 5回測定の平均結果をCSVに保存
    with open("benchmark_repeat_results.csv", "w",
                newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["Method", "Average Time (seconds)"])
        writer.writerows(repeat_results)

    print("5回測定の平均結果をCSVに保存しました。")

    # TODO 11: 結果を表にまとめる
    print("\n=== TODO 11: 結果の表 ===")

    
    
    results = [
        ["Category", "Method", "Value", "Unit"],
        
        ["Search (5-run avg)", "Linear", repeat_results[0][1], "seconds"],
        ["Search (5-run avg)", "Binary", repeat_results[1][1], "seconds"],
        ["Search (5-run avg)", "Dictionary", repeat_results[2][1], "seconds"],
        ["Sorting (5-run avg)", "Python sorted", sorted_average, "seconds"],
        ["Sorting (5-run avg)", "Insertion Sort", insertion_average, "seconds"],
        ["Build (5-run avg)", "Dictionary", dict_build_average, "seconds"],
        ["Stock Update (5-run avg)", "Linear", update_results["Linear"], "seconds"],
        ["Stock Update (5-run avg)", "Binary", update_results["Binary"], "seconds"],
        ["Stock Update (5-run avg)", "Dictionary", update_results["Dictionary"], "seconds"],
        ["Memory (5-run avg)", "Linear", memory_results["Linear"], "KB"],
        ["Memory (5-run avg)", "Binary", memory_results["Binary"], "KB"],
        ["Memory (5-run avg)", "Dictionary", memory_results["Dictionary"], "KB"]
    ]



    with open("benchmark_results.csv", "w",
              newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerows(results)

    for row in results:
        print(row)

    print("CSVファイルを保存しました。")


    # TODO 11: ソート時間のグラフ
    methods = ["Python sorted", "Insertion Sort"]
    times = [sorted_average, insertion_average]

    plt.figure(figsize=(8, 5))
    plt.bar(methods, times)

    plt.title("Sorting Time Comparison")
    plt.xlabel("Sorting Method")
    plt.ylabel("Time (seconds)")

    plt.tight_layout()
    plt.savefig("sorting_comparison.png")
    plt.close()

    print("グラフを保存しました。")


    # TODO 11: 検索時間のグラフ
    search_methods = ["Linear", "Binary", "Dictionary"]
    search_times = [
    repeat_results[0][1] * 1000,
    repeat_results[1][1] * 1000,
    repeat_results[2][1] * 1000
]

    plt.figure(figsize=(8, 5))
    plt.bar(search_methods, search_times)
    plt.title("Search Time Comparison")
    plt.xlabel("Search Method")
    plt.ylabel("Time (milliseconds)")
    plt.tight_layout()
    plt.savefig("search_comparison.png")
    plt.close()

    # TODO 11: メモリ使用量のグラフ
    memory_methods = ["Linear", "Binary", "Dictionary"]
    memory_values = [
        memory_results["Linear"],
        memory_results["Binary"],
        memory_results["Dictionary"]
    ]

    plt.figure(figsize=(8, 5))
    plt.bar(memory_methods, memory_values)
    plt.title("Memory Usage Comparison")
    plt.xlabel("Search Method")
    plt.ylabel("Peak Memory (KB)")
    plt.tight_layout()
    plt.savefig("memory_comparison.png")
    plt.close()

    print("検索時間とメモリ使用量のグラフを保存しました。")



    # TODO 12: 理論計算量と実測結果の比較
    print("\n=== TODO 12: 理論計算量と実測結果 ===")

    print("\n【検索アルゴリズム】")
    print(f"Linear Search (O(N)): {repeat_results[0][1]:.6f} 秒")
    print(f"Binary Search (O(log N)): {repeat_results[1][1]:.6f} 秒")
    print(f"Dictionary Search (平均 O(1)): {repeat_results[2][1]:.6f} 秒")
    print("\n【ソートアルゴリズム】")
    print(f"Python sorted (O(N log N)): {sorted_average:.6f} 秒")
    print(f"Insertion Sort (O(N²)): {insertion_average:.6f} 秒")
    print("\n【前処理を含む検索の総時間（1回測定）】")
    print(f"Linear: {linear_build + linear_time:.6f} 秒")
    print(f"Binary: {sorted_build + binary_time:.6f} 秒")
    print(f"Dictionary: {dict_build + dict_time:.6f} 秒")
    print("\n【考察】")
    print("辞書検索は平均 O(1) で、今回の実測でも最も高速だった。")
    print("二分探索は O(log N) で、線形探索より高速だった。")
    print("挿入ソートは O(N²) で、Python sorted より時間がかかった。")
    print("ただし、前処理時間やデータ数によって結果は変わる。")


    
    







if __name__ == "__main__":
    run_benchmark()
    run_todo7_12()
