
# C5：在庫管理
#
# 商品IDをキーとする辞書 products_by_id を正本として、
# 在庫数を読み書きする。


def _find(products_by_id, product_id):
    product = products_by_id.get(product_id)
    if product is None:
        raise KeyError(f"商品ID {product_id} は存在しません")
    return product


def _check_quantity(quantity):
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        raise ValueError(f"数量は正の整数である必要があります（{quantity!r}）")


def get_stock(products_by_id, product_id):
    """現在の在庫数を返す"""
    return _find(products_by_id, product_id)["stock"]


def purchase(products_by_id, product_id, quantity):
    """商品を購入する"""
    product = _find(products_by_id, product_id)
    _check_quantity(quantity)

    if product["stock"] < quantity:
        return False

    product["stock"] -= quantity
    return True


def restock(products_by_id, product_id, quantity):
    """商品を入荷する"""
    product = _find(products_by_id, product_id)
    _check_quantity(quantity)
    product["stock"] += quantity


# ------------------------------------------------------------
# Advanced E：複数の商品をまとめて購入する処理
# ------------------------------------------------------------

def purchase_multiple(products_by_id, orders):
    """
    複数の商品をまとめて購入する。

    最初にすべての商品の在庫を確認する。
    すべての在庫が足りる場合だけ、在庫を減らす。

    戻り値：
    True  = 購入成功
    False = 在庫不足（在庫は変更しない）
    """

    # Step 1：すべての商品の在庫を確認する
    for product_id, quantity in orders.items():
        product = _find(products_by_id, product_id)
        _check_quantity(quantity)

        if product["stock"] < quantity:
            return False

    # Step 2：すべての在庫が足りたら在庫を減らす
    for product_id, quantity in orders.items():
        products_by_id[product_id]["stock"] -= quantity

    return True
