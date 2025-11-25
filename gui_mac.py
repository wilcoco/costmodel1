import tkinter as tk
from tkinter import ttk, messagebox
from cost_calc import MaterialCostInput, calc_material_cost_per_piece


class CostCalcApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("PL Injection Cost (macOS)")
        self.geometry("520x520")
        self.resizable(False, False)

        self._build_ui()

    def _build_ui(self) -> None:
        padding = {"padx": 8, "pady": 6}

        frm = ttk.Frame(self)
        frm.pack(fill=tk.BOTH, expand=True, **padding)

        row = 0
        # 제품 1EA 순중량 (g)
        ttk.Label(frm, text="제품중량 (g/EA)").grid(row=row, column=0, sticky=tk.W)
        self.ent_product_weight = ttk.Entry(frm)
        self.ent_product_weight.grid(row=row, column=1, sticky=tk.EW)
        row += 1

        # CVT
        ttk.Label(frm, text="CVT (shot당 개수)").grid(row=row, column=0, sticky=tk.W)
        self.ent_cavity = ttk.Entry(frm)
        self.ent_cavity.grid(row=row, column=1, sticky=tk.EW)
        row += 1

        # SR중량 (g/shot)
        ttk.Label(frm, text="S/R 중량 (g/shot)").grid(row=row, column=0, sticky=tk.W)
        self.ent_sr_weight = ttk.Entry(frm)
        self.ent_sr_weight.grid(row=row, column=1, sticky=tk.EW)
        row += 1

        # LOSS율
        ttk.Label(frm, text="LOSS율 (예: 0.03)").grid(row=row, column=0, sticky=tk.W)
        self.ent_loss_rate = ttk.Entry(frm)
        self.ent_loss_rate.grid(row=row, column=1, sticky=tk.EW)
        row += 1

        # 재료 단가 (원/kg)
        ttk.Label(frm, text="재료단가 (원/kg)").grid(row=row, column=0, sticky=tk.W)
        self.ent_material_price = ttk.Entry(frm)
        self.ent_material_price.grid(row=row, column=1, sticky=tk.EW)
        row += 1

        # 재생 가능 여부
        self.var_can_recycle = tk.BooleanVar(value=True)
        chk = ttk.Checkbutton(frm, text="재생 가능", variable=self.var_can_recycle, command=self._on_toggle_recycle)
        chk.grid(row=row, column=0, columnspan=2, sticky=tk.W)
        row += 1

        # 분쇄 단가 (원/kg)
        ttk.Label(frm, text="분쇄단가 (원/kg)").grid(row=row, column=0, sticky=tk.W)
        self.ent_crush_price = ttk.Entry(frm)
        self.ent_crush_price.grid(row=row, column=1, sticky=tk.EW)
        row += 1

        # SCRAP 단가 (원/kg)
        ttk.Label(frm, text="SCRAP 단가 (원/kg)").grid(row=row, column=0, sticky=tk.W)
        self.ent_scrap_price = ttk.Entry(frm)
        self.ent_scrap_price.grid(row=row, column=1, sticky=tk.EW)
        row += 1

        # 버튼들
        btn_frame = ttk.Frame(frm)
        btn_frame.grid(row=row, column=0, columnspan=2, sticky=tk.EW)
        row += 1

        btn_calc = ttk.Button(btn_frame, text="계산하기", command=self._on_calculate)
        btn_calc.pack(side=tk.LEFT, padx=4)

        btn_clear = ttk.Button(btn_frame, text="초기화", command=self._on_clear)
        btn_clear.pack(side=tk.LEFT, padx=4)

        btn_quit = ttk.Button(btn_frame, text="종료", command=self.destroy)
        btn_quit.pack(side=tk.RIGHT, padx=4)

        # 결과 표시
        self.var_result = tk.StringVar(value="결과가 여기 표시됩니다 (원/EA)")
        lbl_result = ttk.Label(frm, textvariable=self.var_result, foreground="#1a73e8")
        lbl_result.grid(row=row, column=0, columnspan=2, sticky=tk.W)
        row += 1

        # Grid config
        frm.columnconfigure(1, weight=1)

        # 기본값 예시
        self._fill_defaults()
        self._on_toggle_recycle()

    def _fill_defaults(self) -> None:
        self.ent_product_weight.insert(0, "50")
        self.ent_cavity.insert(0, "2")
        self.ent_sr_weight.insert(0, "20")
        self.ent_loss_rate.insert(0, "0.03")
        self.ent_material_price.insert(0, "3000")
        self.ent_crush_price.insert(0, "500")
        self.ent_scrap_price.insert(0, "87")

    def _on_toggle_recycle(self) -> None:
        can = self.var_can_recycle.get()
        # 재생 가능이면 분쇄단가 활성, SCRAP 비활성
        self.ent_crush_price.configure(state=tk.NORMAL if can else tk.DISABLED)
        self.ent_scrap_price.configure(state=tk.NORMAL if not can else tk.DISABLED)

    def _on_clear(self) -> None:
        for e in [
            self.ent_product_weight,
            self.ent_cavity,
            self.ent_sr_weight,
            self.ent_loss_rate,
            self.ent_material_price,
            self.ent_crush_price,
            self.ent_scrap_price,
        ]:
            e.delete(0, tk.END)
        self.var_can_recycle.set(True)
        self.var_result.set("결과가 여기 표시됩니다 (원/EA)")
        self._on_toggle_recycle()

    def _on_calculate(self) -> None:
        try:
            product_weight_g = float(self.ent_product_weight.get())
            cavity = int(self.ent_cavity.get())
            sr_weight_g = float(self.ent_sr_weight.get())
            loss_rate = float(self.ent_loss_rate.get())
            material_price_per_kg = float(self.ent_material_price.get())
            can_recycle = self.var_can_recycle.get()
            crush_price_per_kg = float(self.ent_crush_price.get() or 0.0)
            scrap_price_per_kg = float(self.ent_scrap_price.get() or 0.0)
        except ValueError:
            messagebox.showerror("입력 오류", "숫자 형식이 올바르지 않습니다. 입력값을 확인하세요.")
            return

        if cavity <= 0:
            messagebox.showerror("입력 오류", "CVT는 1 이상이어야 합니다.")
            return

        if loss_rate < 0:
            messagebox.showerror("입력 오류", "LOSS율은 0 이상이어야 합니다.")
            return

        if material_price_per_kg < 0:
            messagebox.showerror("입력 오류", "재료단가는 0 이상이어야 합니다.")
            return

        try:
            inp = MaterialCostInput(
                product_weight_g=product_weight_g,
                cavity=cavity,
                sr_weight_g=sr_weight_g,
                loss_rate=loss_rate,
                material_price_per_kg=material_price_per_kg,
                can_recycle=can_recycle,
                crush_price_per_kg=crush_price_per_kg,
                scrap_price_per_kg=scrap_price_per_kg,
            )
            cost = calc_material_cost_per_piece(inp)
        except Exception as e:  # noqa: BLE001
            messagebox.showerror("계산 오류", f"계산 중 오류가 발생했습니다: {e}")
            return

        self.var_result.set(f"제품 1EA 재료비: {cost:.6f} 원/EA")


if __name__ == "__main__":
    app = CostCalcApp()
    app.mainloop()
