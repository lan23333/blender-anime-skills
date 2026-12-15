"""Make a grayscale face-shadow threshold map from ordered, growing white masks.

The output is an artistic light-sweep field, not a metric signed distance image.
Requires Python 3.10+, Pillow, NumPy and SciPy. Input order is significant.
"""
from pathlib import Path
import argparse

import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt


def white_mask(path):
    with Image.open(path) as im:
        if im.mode not in {"1", "L", "LA", "P", "RGB", "RGBA"}:
            raise ValueError(f"{path.name} 需使用 8 位灰度或 RGB 黑白图")
        if "A" in im.mode or "transparency" in im.info:
            if im.convert("RGBA").getchannel("A").getextrema() != (255, 255):
                raise ValueError(f"{path.name} 含透明像素，请先合并到黑底")
        if im.mode in {"RGB", "RGBA", "P"}:
            rgb = np.asarray(im.convert("RGB"))
            if np.ptp(rgb, axis=-1).max() > 2:
                raise ValueError(f"{path.name} 含彩色区域，请明确导出单通道遮罩")
        return np.asarray(im.convert("L")) >= 128


def field(paths):
    count = len(paths)
    if not 2 <= count <= 64:
        raise ValueError("按白区从小到大传入 2 至 64 张图，课程例子使用 6 至 8 张")
    levels = np.linspace(1.0, 0.0, count + 2)
    prev = None
    changed = False
    for i, path in enumerate(paths, start=1):
        curr = white_mask(path)
        if prev is None:
            prev = np.zeros_like(curr)
            # Never-shadowed pixels receive a value below the last key.
            result = np.full(curr.shape, round(levels[-2] * 32767.5), dtype=np.uint16)
        if curr.shape != prev.shape:
            raise ValueError(f"{path.name} 的尺寸与第一张不一致")
        lost = prev & ~curr
        if lost.any():
            y, x = np.unravel_index(lost.argmax(), curr.shape)
            raise ValueError(f"{path.name} 比前一张少了 {lost.sum()} 个白像素，"
                             f"首处 (x={x}, y={y})，请核对顺序、对齐与遮罩")
        new = curr & ~prev
        if new.any():
            changed |= i > 1
            hi, lo = levels[i - 1], levels[i]
            if prev.any() and not curr.all():
                # Interpolate the arrival of the shadow between two drawn boundaries.
                left = distance_transform_edt(~prev)[new]
                right = distance_transform_edt(curr)[new]
                fraction = left / (left + right)
            else:
                fraction = 0.5
            value = hi - (hi - lo) * fraction
            # Keep every key recoverable under a strict test even after quantization.
            result[new] = np.clip(np.rint(value * 65535), np.floor(lo * 65535) + 1,
                                  np.ceil(hi * 65535) - 1).astype(np.uint16)
        prev = curr
    if not changed:
        raise ValueError("所有遮罩均相同，无法推导阴影移动方向")
    return result, levels[1:-1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("masks", nargs="+", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.suffix.lower() != ".png" or args.output.exists():
        parser.error("请指定未被占用的 .png 输出路径")
    try:
        values, cutoffs = field(args.masks)
        args.output.parent.mkdir(exist_ok=True, parents=True)
        with args.output.open("xb") as file:
            Image.fromarray(values).save(file, format="PNG")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print("16 位数据图", args.output, " 读取时使用 Non-Color")
    for path, cutoff in zip(args.masks, cutoffs):
        print(f"{path.name}  Field > {cutoff:.9f}")


if __name__ == "__main__":
    main()
