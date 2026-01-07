// types.ts

export interface PaymentMethod {
  id: string;
  type: 'credit' | 'debit' | 'paypal';
  cardNumber: string;
  expirationDate: string;
  cvv: string;
  billingAddress: Address;
}

export interface Address {
  street: string;
  city: string;
  state: string;
  zip: string;
  country: string;
}

export interface Payment {
  id: string;
  amount: number;
  currency: string;
  paymentMethod: PaymentMethod;
  paymentDate: Date;
  status: 'pending' | 'success' | 'failure';
}

export interface PaymentResponse {
  paymentId: string;
  transactionId: string;
  status: 'pending' | 'success' | 'failure';
  message: string;
}

export enum PaymentStatus {
  PENDING = 'pending',
  SUCCESS = 'success',
  FAILURE = 'failure',
}

export type PaymentProcessorError = {
  code: string;
  message: string;
};