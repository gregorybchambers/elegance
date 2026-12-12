export type Order = {
  id: string;
  status: "pending" | "shipped" | "cancelled";
  trackingNumber?: string;
  cancelReason?: string;
  lines: { sku: string; quantity: number; unitPriceCents: number }[];
};

const STATUSES = ["pending", "shipped", "cancelled"];

export function isValidStatus(s: string): boolean {
  return ["pending", "shipped", "cancelled"].includes(s);
}

export function orderTotalCents(order: Order): number {
  let total = 0;
  for (const line of order.lines) {
    total += line.quantity * line.unitPriceCents;
  }
  return total;
}

export function describe(order: Order): string {
  if (order.status === "shipped") {
    if (!order.trackingNumber) {
      throw new Error("shipped order without tracking number");
    }
    return `Shipped, tracking ${order.trackingNumber}`;
  }
  if (order.status === "cancelled") {
    return `Cancelled: ${order.cancelReason ?? "no reason given"}`;
  }
  return "Pending";
}

export function totalsBySku(orders: Order[]): Map<string, number> {
  const totals = new Map<string, number>();
  for (const order of orders) {
    for (const line of order.lines) {
      const previous = totals.get(line.sku) ?? 0;
      totals.set(line.sku, previous + line.quantity);
    }
  }
  return totals;
}
