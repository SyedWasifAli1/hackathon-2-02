"use client";

import { Button } from "@/components/ui/button";

interface TaskStatusToggleProps {
  completed: boolean;
  onToggle: () => void;
  disabled?: boolean;
}

export function TaskStatusToggle({ completed, onToggle, disabled = false }: TaskStatusToggleProps) {
  return (
    <Button
      onClick={onToggle}
      disabled={disabled}
      variant={completed ? "default" : "outline"}
      className={`${completed
        ? "bg-[#4a6fa5] hover:bg-[#3a5a85] text-[#fafafa]"
        : "bg-[#fafafa] hover:bg-[#d4e4f7] text-[#4a6fa5] border-[#d4e4f7]"
      }`}
    >
      {completed ? "Completed" : "Mark Complete"}
    </Button>
  );
}