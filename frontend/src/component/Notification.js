import React from 'react';
import { cn } from '../lib/utils';

// A reusable notification component for success or error messages.
const Notification = ({ message, type }) => {
  if (!message) return null;

  const isError = type === 'error';
  
  return (
    <div className={cn(
      "mt-6 p-4 rounded-lg border",
      isError 
        ? "bg-destructive/10 border-destructive/20 text-destructive" 
        : "bg-green-500/10 border-green-500/20 text-green-400"
    )}>
      <div className="flex items-center space-x-3">
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          {isError ? (
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          ) : (
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
          )}
        </svg>
        <p className="text-sm font-medium">{message}</p>
      </div>
    </div>
  );
};

export default Notification;
