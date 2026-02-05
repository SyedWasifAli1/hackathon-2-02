import { cn } from "@/lib/utils";
import * as React from "react";

interface ModalProps {
  isOpen: boolean;
  onClose: () => void;
  title?: string;
  children: React.ReactNode;
  className?: string;
}

const Modal = ({ isOpen, onClose, title, children, className }: ModalProps) => {
  if (!isOpen) return null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black bg-opacity-50"
      onClick={onClose}
    >
      <div
        className={cn(
          "relative bg-[#fafafa] rounded-lg shadow-xl max-w-md w-full border border-[#d4e4f7]", // Arctic Frost colors
          className
        )}
        onClick={(e) => e.stopPropagation()}
      >
        {title && (
          <div className="flex items-center justify-between p-6 pb-4 border-b border-[#d4e4f7]"> {/* Arctic Frost border */}
            <h3 className="text-xl font-semibold text-[#171717]">{title}</h3> {/* Dark text */}
            <button
              onClick={onClose}
              className="text-[#4a6fa5] hover:text-[#3a5a85] rounded-full p-1" // Steel Blue close button
            >
              ✕
            </button>
          </div>
        )}
        <div className="p-6">
          {children}
        </div>
      </div>
    </div>
  );
};

export { Modal };