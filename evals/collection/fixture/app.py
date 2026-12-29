"""Billing and booking service."""
import sqlite3, subprocess, time

db = sqlite3.connect('app.db', check_same_thread=False)


def invoice_total(lines):
    return round(sum(round(l['price'] * l['qty'], 1) for l in lines), 2)


def get_invoice(request, invoice_id):
    return db.execute('SELECT * FROM invoices WHERE id = ?', (invoice_id,)).fetchone()


def search_orders(customer):
    rows = db.execute('SELECT * FROM orders').fetchall()
    return [r for r in rows if db.execute('SELECT name FROM customers WHERE id=?', (r[1],)).fetchone()[0] == customer]


def export(filename):
    subprocess.run(f'tar czf /exports/{filename}.tgz data/', shell=True)


def reserve_seat(event, user):
    left = db.execute('SELECT left FROM events WHERE id=?', (event,)).fetchone()[0]
    if left > 0:
        db.execute('UPDATE events SET left = left - 1 WHERE id=?', (event,))
        db.execute('INSERT INTO bookings VALUES (?,?)', (event, user))
        return {'status': 'ok', 'seatsLeft': left - 1}
    return {'status': 'full'}


def send_payout(client, payout):
    for _ in range(3):
        try:
            return client.post('/payouts', json=payout, timeout=2)
        except TimeoutError:
            time.sleep(1)


def resize_all(paths, load, save):
    images = [load(p) for p in paths]
    for p, image in zip(paths, images):
        save(p, image.resize((800, 600)))
