
import time


# --------------------------------------------------
# Basic Price Sorting
# --------------------------------------------------

def sort_by_price(products, descending=False):
    return sorted(
        products,
        key=lambda p: p["price"],
        reverse=descending
    )


# --------------------------------------------------
# Insertion Sort
# --------------------------------------------------

def sort_by_price_insertion(products):
    result = products.copy()

    for i in range(1, len(result)):
        current = result[i]
        j = i - 1

        while j >= 0 and result[j]["price"] > current["price"]:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


# --------------------------------------------------
# Bubble Sort
# --------------------------------------------------

def sort_by_price_bubble(products):
    result = products.copy()
    n = len(result)

    for i in range(n):
        for j in range(0, n - i - 1):
            if result[j]["price"] > result[j + 1]["price"]:
                result[j], result[j + 1] = (
                    result[j + 1], result[j]
                )

    return result


# --------------------------------------------------
# Selection Sort
# --------------------------------------------------

def sort_by_price_selection(products):
    result = products.copy()
    n = len(result)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if result[j]["price"] < result[min_index]["price"]:
                min_index = j

        result[i], result[min_index] = (
            result[min_index], result[i]
        )

    return result


# --------------------------------------------------
# Compare Sorting Time
# --------------------------------------------------

def compare_sort_time(products):
    print("\n--- SORTING TIME COMPARISON ---")

    methods = {
        "Python sorted": sort_by_price,
        "Insertion Sort": sort_by_price_insertion,
        "Bubble Sort": sort_by_price_bubble,
        "Selection Sort": sort_by_price_selection
    }

    for name, function in methods.items():
        start = time.perf_counter()
        function(products)
        end = time.perf_counter()

        print(f"{name:<20}: {end - start:.6f} seconds")


# --------------------------------------------------
# Compare Different Product Counts
# --------------------------------------------------

def compare_product_counts(data_factory):
    print("\n--- PRODUCT COUNT COMPARISON ---")

    for count in [10, 100, 1000]:
        products = data_factory(count)

        if not products:
            print(f"{count} products: No data available")
            continue

        start = time.perf_counter()
        sort_by_price(products)
        end = time.perf_counter()

        print(
            f"Requested {count}, "
            f"available {len(products)}: "
            f"{end - start:.6f} seconds"
        )


# --------------------------------------------------
# Demonstrate Stable Sort
# --------------------------------------------------

def demonstrate_stable_sort(products):
    print("\n--- STABLE SORT DEMONSTRATION ---")

    result = sort_by_price(products)

    print("Products with the same price keep their original order:")

    for product in result:
        print(
            f"ID: {product['id']}, "
            f"Name: {product['name']}, "
            f"Price: {product['price']}"
        )


# --------------------------------------------------
# Check Sorting Directions
# --------------------------------------------------

def check_sort_directions(products):
    print("\n--- CHECK SORT DIRECTIONS ---")

    ascending = sort_by_price(products)
    descending = sort_by_price(products, descending=True)

    print("Ascending order:")
    print([p["price"] for p in ascending])

    print("Descending order:")
    print([p["price"] for p in descending])

    print(
        "Ascending correct:",
        all(
            ascending[i]["price"] <= ascending[i + 1]["price"]
            for i in range(len(ascending) - 1)
        )
    )

    print(
        "Descending correct:",
        all(
            descending[i]["price"] >= descending[i + 1]["price"]
            for i in range(len(descending) - 1)
        )
    )
