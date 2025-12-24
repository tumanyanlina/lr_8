import logging

logging.basicConfig(
    level=logging.INFO,
    filename="app.log",
    filemode="w",
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def divide(a, b):
    logging.info(f"divide({a}, {b}) вызвана")
    if b == 0:
        logging.error("Деление на ноль")
        return None
    result = a / b
    logging.info(f"Результат = {result}")
    return result


if __name__ == "__main__":
    divide(10, 2)
    divide(10, 0)