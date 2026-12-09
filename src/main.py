from utils.output_rich import Rich
from core.one_dimentional_optimization import OneDimensionalOptimization
from core.plot_builder import plot_search_process


def main():
    """Точка входа - вынос кода в метод"""
    opt = OneDimensionalOptimization()
    x_min, f_min = opt.golden_method()

    cols = ["k", "a", "b", "x1", "x2", "f1", "f2", "b-a"]
    rows = []
    for it in opt.list_of_points_x:
        # Округляем
        rows.append([
            it.k,
            f"{it.a:.5f}",
            f"{it.b:.5f}",
            f"{it.x1:.5f}",
            f"{it.x2:.5f}",
            f"{it.f1:.5f}",
            f"{it.f2:.5f}",
            f"{it.length:.6f}"
        ])

    Rich.print_table(
        title="Итерации метода золотого сечения",
        cols=cols,
        rows=rows
    )

    Rich.print_spacer()
    Rich.simple_log(f"Точка минимума: x_min ≈ {x_min:.6f}")
    Rich.simple_log(f"Значение функции: f_min ≈ {f_min:.6f}")
    Rich.success_log(
        f"Вычисления завершены. Количество итераций: {len(opt.list_of_points_x)}")
    Rich.print_spacer()

    # 4. Построение графика
    Rich.enter_log("Построение графика процесса поиска")

    plot_search_process(opt, x_min, f_min,
                        max_iter_to_show=None,
                        save_path="plots/search_process.png")

    Rich.simple_log("График сохранён в папку plots/")


if __name__ == "__main__":
    Rich.debug_log("Запуск вычислений")

    main()
