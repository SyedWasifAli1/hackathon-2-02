import { cn } from "@/lib/utils";
import * as React from "react";

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "default" | "destructive" | "outline" | "secondary" | "ghost" | "link";
  size?: "default" | "sm" | "lg" | "icon";
}

const variantStyles = {
  default: "bg-[#4a6fa5] text-[#fafafa] hover:bg-[#3a5a85]", // Steel Blue background with Crisp White text
  destructive: "bg-red-500 text-[#fafafa] hover:bg-red-600", // Using red for destructive actions
  outline: "border border-[#4a6fa5] bg-transparent hover:bg-[#d4e4f7]", // Steel Blue border with Ice Blue hover
  secondary: "bg-[#c0c0c0] text-[#171717] hover:bg-[#a0a0a0]", // Silver background with dark text
  ghost: "hover:bg-[#d4e4f7] hover:text-[#4a6fa5]", // Ice Blue hover effect
  link: "underline-offset-4 hover:underline text-[#4a6fa5]", // Steel Blue link
};

const sizeStyles = {
  default: "h-10 px-4 py-2 rounded-md",
  sm: "h-9 px-3 py-2 rounded-md",
  lg: "h-11 px-8 py-2 rounded-md",
  icon: "h-10 w-10 rounded-md",
};

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant = "default", size = "default", ...props }, ref) => {
    return (
      <button
        className={cn(
          "inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium ring-offset-background transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50",
          variantStyles[variant],
          sizeStyles[size],
          className
        )}
        ref={ref}
        {...props}
      />
    );
  }
);
Button.displayName = "Button";

export { Button };