
import logging
from pathlib import Path

# Create logs folder
Path("logs").mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/data_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def validate_order(order):
    try:
        quantity = int(order["Quantity"])
        unit_price = float(order["UnitPrice"])

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        if unit_price < 0:
            raise ValueError("Unit price cannot be negative")

        logging.info("Order %s validated successfully", order["OrderID"])
        return True

    except (ValueError, KeyError) as error:
        order_id = order.get("OrderID", "UNKNOWN")
        logging.error("Order %s failed validation: %s", order_id, error)
        return False
