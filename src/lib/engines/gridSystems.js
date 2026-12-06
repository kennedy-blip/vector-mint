export const PHI = (1 + Math.sqrt(5)) / 2;
export function goldenCircles(cx, cy, height, count = 6) { return Array.from({ length: count }, (_, i) => ({ cx, cy, r: height / (2 * PHI ** i) })); }
export function snap(value, step = 8) { return Math.round(value / step) * step; }