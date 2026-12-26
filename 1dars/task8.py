class TaskManager:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title: str) -> None:
        task = (self.next_id, title, False)

        self.tasks.append(task)
        self.next_id += 1

    def complete_task(self, task_id: int) -> None:
        for index, task in enumerate(self.tasks):
            if task[0] == task_id:
                self.tasks[index] = (task[0], task[1], True)
                return

        raise ValueError("Vazifa topilmadi.")

    def delete_task(self, task_id: int) -> None:
        for task in self.tasks:
            if task[0] == task_id:
                self.tasks.remove(task)
                return

        raise ValueError("Vazifa topilmadi.")

    def list_tasks(self) -> None:
        if not self.tasks:
            print("Vazifalar mavjud emas.")
            return

        for task_id, title, status in self.tasks:
            holat = "Bajarildi" if status else "Bajarilmadi"

            print(f"ID: {task_id} | Vazifa: {title} | Holat: {holat}")


manager = TaskManager()

manager.add_task("Python loyihasini tugatish")
manager.add_task("MySQL bilan ishlashni o'rganish")

manager.complete_task(1)
manager.delete_task(2)

manager.list_tasks()