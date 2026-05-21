# Клас вузла однозв’язного списку
class Node:
    def __init__(self, data):
        self.data = data      # значення вузла
        self.next: "Node | None" = None     # посилання на наступний вузол


# Клас однозв’язного списку
class LinkedList:
    def __init__(self):
        self.head = None      # початок списку

    # Додавання елемента в кінець списку
    def append(self, data):
        new_node = Node(data)

        # Якщо список порожній
        if self.head is None:
            self.head = new_node
            return

        # Ідемо до останнього вузла
        current = self.head
        while current.next:
            current = current.next

        # Додаємо новий вузол в кінець
        current.next = new_node

    # Виведення списку
    def print_list(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    # Реверсування списку
    def reverse(self):
        prev = None                  # попередній вузол
        current = self.head          # поточний вузол

        while current:
            next_node = current.next   # зберігаємо наступний вузол
            current.next = prev        # міняємо напрямок посилання
            prev = current             # рухаємо prev вперед
            current = next_node        # рухаємо current вперед

        # Новою головою стає останній вузол
        self.head = prev

    # Пошук середини списку (для merge sort)
    def get_middle(self, head):
        if head is None:
            return head

        slow = head
        fast = head

        # fast рухається швидше, slow повільніше
        # коли fast доходить до кінця, slow буде посередині
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        return slow

    # Об'єднання двох відсортованих частин
    def sorted_merge(self, left, right):
        # Якщо одна частина порожня
        if left is None:
            return right

        if right is None:
            return left

        # Порівнюємо елементи
        if left.data <= right.data:
            result = left
            result.next = self.sorted_merge(left.next, right)
        else:
            result = right
            result.next = self.sorted_merge(left, right.next)

        return result

    # Merge Sort
    def merge_sort(self, head):
        # Якщо список порожній або має 1 елемент
        if head is None or head.next is None:
            return head

        # Знаходимо середину
        middle = self.get_middle(head)

        # Початок другої половини
        second_half = middle.next

        # Розриваємо список на 2 частини
        middle.next = None

        # Рекурсивно сортуємо обидві половини
        left = self.merge_sort(head)
        right = self.merge_sort(second_half)

        # Зливаємо назад
        return self.sorted_merge(left, right)

    # Запуск сортування для всього списку
    def sort(self):
        self.head = self.merge_sort(self.head)

    # Об'єднання двох відсортованих списків
    @staticmethod
    def merge_two_sorted_lists(list1, list2):
        merged_list = LinkedList()

        merged_list.head = merged_list.sorted_merge(
            list1.head,
            list2.head
        )

        return merged_list


# -------------------------------
# ТЕСТУВАННЯ
# -------------------------------

# Створюємо перший список
list1 = LinkedList()

list1.append(15)
list1.append(3)
list1.append(20)
list1.append(7)
list1.append(10)

print("Початковий список:")
list1.print_list()

# Реверсування
list1.reverse()

print("\nРеверсований список:")
list1.print_list()

# Сортування
list1.sort()

print("\nВідсортований список:")
list1.print_list()

# Другий список
list2 = LinkedList()

list2.append(1)
list2.append(5)
list2.append(12)

print("\nДругий список:")
list2.print_list()

# Об'єднання двох відсортованих списків
merged = LinkedList.merge_two_sorted_lists(list1, list2)

print("\nОб'єднаний відсортований список:")
merged.print_list()