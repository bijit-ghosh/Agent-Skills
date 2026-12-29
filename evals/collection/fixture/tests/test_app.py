import time, threading
from app import invoice_total


def test_total():
    assert invoice_total([{'price': 1.25, 'qty': 1}]) == 1.25


def test_worker_finishes():
    done = []
    threading.Thread(target=lambda: (time.sleep(0.05), done.append(1))).start()
    time.sleep(0.05)
    assert done
