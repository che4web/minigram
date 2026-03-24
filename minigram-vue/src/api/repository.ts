import { apiConstructor } from "./api_base.ts";
import type { Profile, Chat, Message } from "./models.ts";
import axios from "axios";

export const ProfileRepository = apiConstructor<Profile>("profile");
export const MessageRepository = apiConstructor<Message>("message");
export const ChatRepository = apiConstructor<Chat>("chat");
