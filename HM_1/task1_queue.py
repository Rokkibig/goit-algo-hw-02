# task1_queue.py — Імітація обробки заявок за допомогою queue.Queue
from __future__ import annotations

import argparse
import queue
import random
import time
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Any


@dataclass
class Request:
    """Модель заявки для сервісного центру."""
    req_id: int
    created_at: datetime = field(default_factory=datetime.now)
    payload: Dict[str, Any] = field(default_factory=dict)

    def __str__(self) -> str:
        return f"[#{self.req_id} @ {self.created_at.strftime('%H:%M:%S')}] {self.payload}"


def generate_request(counter: int, q: "queue.Queue[Request]") -> int:
    """
    Створює нову заявку та додає її до черги.
    Повертає оновлений лічильник заявок.
    """
    counter += 1
    req = Request(
        req_id=counter,
        payload={
            "customer": f"user_{random.randint(1000, 9999)}",
            "issue": random.choice(["repair", "refund", "diagnostics", "consulting"]),
            "priority": random.choice(["low", "medium", "high"]),
        },
    )
    q.put(req)
    print(f"➕ Заявка додана до черги: {req}")
    return counter


def process_request(q: "queue.Queue[Request]") -> None:
    """
    Якщо черга не порожня — знімає одну заявку з черги та "обробляє" її.
    Інакше виводить повідомлення, що черга порожня.
    """
    if q.empty():
        print("ℹ️ Черга порожня — немає що обробляти.")
        return

    req = q.get()
    print(f"⚙️  Обробка заявки: {req}")
    # Імітація часу обробки
    time.sleep(0.2)
    print(f"✅  Завершено: #{req.req_id}. У черзі залишилось: {q.qsize()}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Симуляція системи обробки заявок (queue.Queue).")
    parser.add_argument("--steps", type=int, default=20, help="Кількість ітерацій головного циклу (default: 20).")
    parser.add_argument("--max-new", type=int, default=2, help="Макс. нових заявок за ітерацію (default: 2).")
    parser.add_argument("--sleep", type=float, default=0.5, help="Пауза між ітераціями (сек.) (default: 0.5).")
    args = parser.parse_args()

    q: "queue.Queue[Request]" = queue.Queue()
    counter = 0

    print("🚀 Старт симуляції сервісного центру.")
    print("Натисніть Ctrl+C для переривання.\n")

    try:
        for step in range(1, args.steps + 1):
            print(f"\n— Ітерація {step}/{args.steps} — {datetime.now().strftime('%H:%M:%S')} —")

            # Генерація 0..max_new нових заявок
            new_count = random.randint(0, max(0, args.max_new))
            for _ in range(new_count):
                counter = generate_request(counter, q)

            # Обробка рівно однієї заявки за ітерацію (послідовно)
            process_request(q)

            time.sleep(max(0.0, args.sleep))

        print("\n🧹 Завершення симуляції. Залишок у черзі:", q.qsize())
        while not q.empty():
            # За бажанням можна доробити: автоматично доробити усі заявки
            req = q.get()
            print(f"⏭️  Пропущено (залишилось без обробки): #{req.req_id}")

    except KeyboardInterrupt:
        print("\n⛔ Перервано користувачем. Збереження стану не виконується.")

    print("🏁 Кінець роботи.")


if __name__ == "__main__":
    main()
