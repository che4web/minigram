import type { BaseModel } from "./api_base.ts";

export interface Profile extends BaseModel {
  id: number;
  name: string;
}
export interface Chat extends BaseModel {
  id: number;
  name: string;
}
export interface Message extends BaseModel {
  id: number;
  text: string;
  chat: number;
  author: Profile;
}
