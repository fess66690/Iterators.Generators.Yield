class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.stack = []  # Стек для хранения состояния обхода
        self.current_iterator = None
        self._prepare_iterator(list_of_list)

    def _prepare_iterator(self, data):
        """Подготавливает итератор для обхода данных"""
        if isinstance(data, list):
            self.stack.append((data, 0))
        else:
            self.stack.append(([data], 0))

    def __iter__(self):
        return self

    def __next__(self):
        while self.stack:
            current_list, index = self.stack[-1]

            # Если дошли до конца текущего списка, удаляем его из стека
            if index >= len(current_list):
                self.stack.pop()
                continue

            # Получаем текущий элемент
            item = current_list[index]
            # Увеличиваем индекс
            self.stack[-1] = (current_list, index + 1)

            # Если элемент - список, погружаемся глубже
            if isinstance(item, list):
                if item:  # Если список не пустой
                    self.stack.append((item, 0))
                # Если список пустой, просто пропускаем его
                continue
            else:
                # Возвращаем не-список
                return item

        raise StopIteration


def test_3():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    print(list(FlatIterator(list_of_lists_2)))

if __name__ == '__main__':
    test_3()
