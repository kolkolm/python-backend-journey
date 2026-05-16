class Task:
    def __init__(self, name: str, text: str, priority: str, deadline: str):
        self.name = name 
        self.text = text
        self.priority = priority
        self.status = "waiting"
        self.deadline = deadline
        self.assigned_to = None


class User:
    def __init__(self, name: str):
        self.name = name
        self.tasks = []

class Project:
    def __init__(self, name: str):
       self.name = name
       self.users = {}
       self.tasks = {}

    def add_user(self, user: object):
        if self.users.get(user.name):
            print("A user with this name already exists.")
            return
        self.users[user.name] = user

    def add_task(self, task: object):
        if self.tasks.get(task.name):
            print("A task with this name already exists.")
            return
        self.tasks[task.name] = task

    def issue_to_user(self, name_user: str, name_task: str):
        if self.tasks.get(name_task) and self.users.get(name_user):
            self.tasks.get(name_task).status = "in_progress"
            self.tasks.get(name_task).assigned_to = name_user
            self.users.get(name_user).tasks.append(self.tasks.get(name_task))
            return
        print("Incorrect data")

    def check_all_tasks(self):
        print("\nAll tasks:")
        for task in list(self.tasks.values()):
            if task.assigned_to is not None:
                print(f"{task.name} || {task.assigned_to}")
                continue
            print(task.name)
        print()

    def check_on(self, tag_name: str, tag: str):
        prioritys = ["low","medium","high"]
        statuss = ["waiting","in_progress", "done"]

        if tag_name == "priority":
            if tag not in prioritys:
                print("Invalid search tag")
                return
            print(f"\nTasks on priority: {tag}")
            for task in list(self.tasks.values()):
                if task.priority == tag:
                    print(task.name)
            
        elif tag_name == "status":
            if tag not in statuss:
                print("\nInvalid search tag")
                return
            print(f"Tasks on status: {tag}")
            for task in list(self.tasks.values()):
                if task.status == tag:
                    print(task.name)
        else:
            print("Invalid search tag name")


def main():
    proj = Project("pr1")

    proj.add_user(User("kolkol"))

    proj.add_task(Task("task1", "qwerqwer", "low", "01.01.1001"))
    proj.add_task(Task("task2", "asdfasdf", "low", "02.02.1002"))

    proj.issue_to_user("kolkol", "task1")

    proj.check_all_tasks()

    proj.check_on("priority", "low")

if __name__ == "__main__":
    main()