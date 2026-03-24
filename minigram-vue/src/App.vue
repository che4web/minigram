<script setup lang="ts">
import { ChatRepository, MessageRepository } from "./api/repository";
import { ref, onMounted } from "vue";

import { connect, StringCodec } from "nats.ws";

const chatList = ref({});
const getChat = async () => {
  chatList.value = await ChatRepository.filter({});
};
const activeChat = ref<Number>(0);
const messagesList = ref({});

const typing = ref<String>("");

const getMessages = async () => {
  if (activeChat.value) {
    messagesList.value = await MessageRepository.filter({
      chat: activeChat.value,
    });
  }
};

const selectChat = (id: Number) => {
  activeChat.value = id;
  getMessages();
};
let nc;
onMounted(async () => {
  getChat();
  nc = await connect({
    servers: ["ws://localhost:8080"],
  });

  // create a codec
  const sc = StringCodec();
  // create a simple subscriber and iterate over messages
  // matching the subscription
  const sub = nc.subscribe("messages.>");
  (async () => {
    for await (const m of sub) {
      let data = JSON.parse(sc.decode(m.data));
      console.log(`[${sub.getProcessed()}]: ${data}`);
      console.log(data.chat, activeChat.value);
      if (activeChat.value == data.chat) {
        messagesList.value.results.push(data);
      }
    }
    console.log("subscription closed");
  })();
  const sub_typ = nc.subscribe("typing");
  (async () => {
    for await (const m of sub_typ) {
      console.log(`[${sub.getProcessed()}]: ${sc.decode(m.data)}`);
      typing.value = sc.decode(m.data);
    }

    console.log("subscription closed");
  })();
});

const messageText = ref<String>("");
const authorId = ref<Number>(1);

const saveMessgages = async () => {
  let m = {
    chat: activeChat.value,
    text: messageText.value,
    author: authorId.value,
  };
  let m_response = await MessageRepository.save(m);
  messagesList.value.results.push(m_response);
};

const sendTypeing = (val) => {
  console.log(val.target.value);
  nc.publish("typing", val.target.value);
};
</script>

<template>
  <h1>hello minigram</h1>
  <div class="row">
    <div class="col-4">
      <div v-for="chat in chatList.results" @click="selectChat(chat.id)">
        {{ chat.id }} {{ chat.name }}
      </div>
    </div>
    <div class="col-8">
      <div v-for="messages in messagesList.results">
        {{ messages.id }}автор:<b>{{ messages.author?.name }} </b> текст:
        {{ messages.text }}
      </div>

      <span> текс </span> <input v-model="messageText" @input="sendTypeing" />
      <span> автор</span> <input v-model="authorId" />
      <button @click="saveMessgages">save</button>
    </div>
  </div>
  <div>Пишет {{ typing }}</div>
</template>

<style scoped></style>
