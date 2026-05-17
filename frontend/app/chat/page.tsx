"use client";

import { useEffect, useState, useRef } from "react";
import { getUsers, getChat, sendMessage } from "@/services/chat";
import { ChatMessage } from "@/types/chat";

export default function ChatPage() {
  const [users, setUsers] = useState<string[]>([]);
  const [selectedUser, setSelectedUser] = useState<string | null>(null);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);

  const bottomRef = useRef<HTMLDivElement | null>(null);

  const fetchUsers = async () => {
    try {
      const data = await getUsers();
      setUsers(data);
    } catch (err) {
      console.error(err);
    }
  };

  const fetchMessages = async (userId: string) => {
    try {
      const data = await getChat(userId);
      setMessages(data);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    fetchUsers();
  }, []);

  useEffect(() => {
    if (users.length > 0 && !selectedUser) {
      setSelectedUser(users[0]);
    }
  }, [users]);

  useEffect(() => {
    if (!selectedUser) return;

    fetchMessages(selectedUser);

    const interval = setInterval(() => {
      fetchMessages(selectedUser);
      fetchUsers();
    }, 5000);

    return () => clearInterval(interval);
  }, [selectedUser]);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim() || !selectedUser) return;

    setSending(true);
    try {
      await sendMessage(selectedUser, input);
      setInput("");
      await fetchMessages(selectedUser);
    } catch (err) {
      console.error(err);
    }
    setSending(false);
  };

  return (
    <div className="flex h-screen bg-(--color-bg-base) text-(--color-text-primary)">

      {/* 👥 Sidebar */}
      <div className="w-65 border-r border-(--color-border) bg-(--color-bg-surface) flex flex-col">

        <div className="p-4 border-b border-(--color-border)">
          <h2 className="text-sm font-semibold">Conversations</h2>
        </div>

        <div className="flex-1 overflow-y-auto scrollbar-thin p-2 space-y-1">
          {users.length === 0 && (
            <p className="text-(--color-text-muted) text-xs px-2">
              No chats yet
            </p>
          )}

          {users.map((user) => (
            <div
              key={user}
              onClick={() => setSelectedUser(user)}
              className={`px-3 py-2 rounded-md cursor-pointer text-sm transition-all ${
                selectedUser === user
                  ? "bg-(--color-accent-bg) text-(--color-accent)"
                  : "text-(--color-text-secondary) hover:bg-(--color-bg-hover) hover:text-white"
              }`}
            >
              {user}
            </div>
          ))}
        </div>
      </div>

      {/* 💬 Chat Area */}
      <div className="flex-1 flex flex-col">

        {/* Header */}
        <div className="px-6 py-3 border-b border-(--color-border) bg-(--color-bg-surface)">
          <p className="text-sm font-semibold">
            {selectedUser || "Select a user"}
          </p>
        </div>

        {/* Messages */}
        <div className="flex-1 overflow-y-auto px-6 py-4 space-y-3 flex flex-col scrollbar-thin">

          {!selectedUser ? (
            <p className="text-(--color-text-muted) text-sm">
              Select a conversation
            </p>
          ) : messages.length === 0 ? (
            <p className="text-(--color-text-muted) text-sm">
              No messages yet
            </p>
          ) : (
            messages.map((msg) => (
              <div
                key={msg.id}
                className={`flex ${
                  msg.role === "user" ? "justify-start" : "justify-end"
                }`}
              >
                <div
                  className={`max-w-[70%] px-4 py-2 rounded-lg text-sm leading-relaxed ${
                    msg.role === "user"
                      ? "bg-(--color-bg-raised) text-(--color-text-primary)"
                      : "bg-(--color-accent) text-white"
                  }`}
                >
                  {msg.message}
                </div>
              </div>
            ))
          )}

          <div ref={bottomRef} />
        </div>

        {/* Input */}
        {selectedUser && (
          <div className="p-4 border-t border-(--color-border) bg-(--color-bg-surface) flex gap-2">

            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && handleSend()}
              placeholder="Type a message..."
              className="flex-1 bg-(--color-bg-raised) border border-(--color-border) rounded-md px-3 py-2 text-sm outline-none focus:border-(--color-accent) transition"
            />

            <button
              onClick={handleSend}
              disabled={sending}
              className="px-4 py-2 rounded-md bg-(--color-accent) hover:bg-(--color-accent-light) text-white text-sm font-medium disabled:opacity-50"
            >
              {sending ? "Sending..." : "Send"}
            </button>

          </div>
        )}
      </div>
    </div>
  );
}