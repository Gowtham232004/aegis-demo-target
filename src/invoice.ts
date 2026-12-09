export interface InvoiceItem {
  sku: string;
  qty: number;
  unitPrice: number;
}

export function totalCents(items: Array<{ sku: string; qty: number }>): number {
  return items.reduce((sum, item) => sum + item.qty * item.unitPrice, 0);
}
