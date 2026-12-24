export interface InvoiceItem {
  sku: string;
  qty: number;
  unitPrice: number;
}

export function totalCents(items: Array<InvoiceItem>): number {
  return items.reduce((sum, item) => sum + item.qty * item.unitPrice, 0);
}
