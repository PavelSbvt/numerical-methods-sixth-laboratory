"""
Модуль для вычиления параметров одномерной оптимизации
"""
import math
from dataclasses import dataclass


@dataclass
class IterationDataOfGoldenMethod:
    """
    Датакласс для хранения информации по каждой итерации метода золотого сечения -
    внешние граничные точки, внутренние точки, длина отрезка.
    """
    k: int
    a: float
    b: float
    x1: float
    x2: float
    f1: float
    f2: float
    length: float


class OneDimensionalOptimization:
    """
    **Одномерная оптимизация методом "золотого" сечения**
    -------------------------------------------------------------------------------------

    Класс, содердащий методы для вычисления одномерной оптимизации нахождения
    наилучшего значения функции на заданном отрезке с заданной точностью.

    Метод одномерной оптимизации оптимизации - метод ``золотого`` сечения

    *Функция:*
    ```python
    1,35cos(0,54x) + 0,78x^2 – 2,06
    ```

    Поля класса:
    -------------------------------------------------------------------------------------

    :ivar eps: Необходимая точность нахождения наилучшего значения функции
        (допустимая погрешность)
    :ivar left_border: Левая граница отрезка поиска
    :ivar right_border: Правая граница отрезка поиска
    :ivar list_of_points_x: список с точками, требующимися для вычисления методом
     золотого сечения. должен хранить четыре точки - границы и две внутренние и
     дополнительную информацию по каждой итерации метода - длина отрезка, границы, прочее
    """

    eps: float|None = None
    left_border: float|None = None
    right_border: float|None = None
    list_of_points_x: list[IterationDataOfGoldenMethod]|None = None

    def __init__(self):
        self.eps = 1e-3
        self.left_border = -5.0
        self.right_border = 5.0
        self.list_of_points_x = []

    def golden_method(self) -> tuple[float,float]:
        """
        Метод для оптимизации нахождения минимума функции на заданном отрезке.

        :return: кортеж из точки x, соответствующей минимуму функции, и
         значения функции в этой точке
        """
        tau = (math.sqrt(5) - 1) / 2  # ≈ 0.618034
        a, b = self.left_border, self.right_border

        # Две внутренние точки
        x1 = a + (1 - tau) * (b - a)
        x2 = a + tau * (b - a)
        f1, f2 = self.func_f(x1), self.func_f(x2)

        self.list_of_points_x.clear()
        k = 0

        while (b - a) > self.eps:
            self.list_of_points_x.append(IterationDataOfGoldenMethod(k, a, b, x1, x2, f1, f2, b - a))

            if f1 <= f2:
                # минимум в [a, x2]; x1 переиспользуется как новая x2
                b, x2, f2 = x2, x1, f1
                x1 = a + (1 - tau) * (b - a)
                f1 = self.func_f(x1)
            else:
                # минимум в [x1, b]; x2 переиспользуется как новая x1
                a, x1, f1 = x1, x2, f2
                x2 = a + tau * (b - a)
                f2 = self.func_f(x2)

            k += 1

        self.list_of_points_x.append(IterationDataOfGoldenMethod(k, a, b, x1, x2, f1, f2, b - a))

        x_min = (a + b) / 2
        return x_min, self.func_f(x_min)

    @staticmethod
    def func_f(x: float) -> float:
        """
        Метод для вычиления значения функции в точке x. Формула функции по варианту
        :param x: вещественное число, x
        :return: вещественное число - значение функции в точке f(x)
        """
        return 1.35 * math.cos(0.54 * x) + 0.78 * x ** 2 - 2.06
