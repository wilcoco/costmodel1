from dataclasses import dataclass
import argparse


@dataclass
class MaterialCostInput:
    product_weight_g: float
    cavity: int
    sr_weight_g: float
    loss_rate: float
    material_price_per_kg: float
    can_recycle: bool
    crush_price_per_kg: float = 0.0
    scrap_price_per_kg: float = 0.0


def calc_material_cost_per_piece(inp: MaterialCostInput) -> float:
    product_weight_shot_kg = (inp.product_weight_g * inp.cavity) / 1000.0
    sr_weight_shot_kg = inp.sr_weight_g / 1000.0

    if inp.can_recycle:
        material_cost_per_shot = (
            product_weight_shot_kg * (1.0 + inp.loss_rate) * inp.material_price_per_kg
            + sr_weight_shot_kg * inp.crush_price_per_kg
        )
    else:
        material_cost_per_shot = (
            (product_weight_shot_kg + sr_weight_shot_kg)
            * (1.0 + inp.loss_rate)
            * inp.material_price_per_kg
            + sr_weight_shot_kg * inp.scrap_price_per_kg
        )

    return material_cost_per_shot / inp.cavity


def _parse_bool(s: str) -> bool:
    v = s.strip().lower()
    if v in ("1", "true", "t", "y", "yes"):  # noqa: PLC1901
        return True
    if v in ("0", "false", "f", "n", "no"):
        return False
    raise argparse.ArgumentTypeError("--can_recycle expects a boolean like true/false or 1/0")


def main() -> None:
    parser = argparse.ArgumentParser(prog="cost_calc", add_help=True)
    parser.add_argument("--product_weight_g", type=float, required=True)
    parser.add_argument("--cavity", type=int, required=True)
    parser.add_argument("--sr_weight_g", type=float, required=True)
    parser.add_argument("--loss_rate", type=float, required=True)
    parser.add_argument("--material_price_per_kg", type=float, required=True)
    parser.add_argument("--can_recycle", type=_parse_bool, required=True)
    parser.add_argument("--crush_price_per_kg", type=float, default=0.0)
    parser.add_argument("--scrap_price_per_kg", type=float, default=0.0)

    args = parser.parse_args()
    inp = MaterialCostInput(**vars(args))
    cost = calc_material_cost_per_piece(inp)
    print(f"{cost:.6f}")


if __name__ == "__main__":
    main()
