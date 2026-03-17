import { useState } from "react";

import { Button } from "@/components/ui/button";

type ChatInputProps = {
  onSubmit: (value: string) => Promise<void>;
  disabled?: boolean;
};

export function ChatInput({ onSubmit, disabled = false }: ChatInputProps) {
  const [value, setValue] = useState("");

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!value.trim() || disabled) return;

    const nextValue = value.trim();
    setValue("");
    await onSubmit(nextValue);
  }

  return (
    <form className="flex flex-col gap-3 sm:flex-row" onSubmit={handleSubmit}>
      <input
        className="h-12 flex-1 rounded-2xl border border-slate-200 bg-white px-4 text-sm outline-none transition focus:border-slate-400 disabled:cursor-not-allowed disabled:bg-slate-100"
        placeholder="说一句你想去做什么"
        value={value}
        onChange={(event) => setValue(event.target.value)}
        disabled={disabled}
      />
      <Button className="h-12 rounded-2xl px-6" disabled={disabled} type="submit">
        发送
      </Button>
    </form>
  );
}
