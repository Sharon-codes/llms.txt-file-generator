import React from 'react';

// A reusable notification component for success or error messages.
const Notification = ({ message, type }) => {
  if (!message) return null;

  const isError = type === 'error';
  const bgColor = isError ? 'bg-red-500/20' : 'bg-green-500/20';
  const borderColor = isError ? 'border-red-500/30' : 'border-green-500/30';
  const textColor = isError ? 'text-red-300' : 'text-green-300';
  const Icon = isError
    ? () => <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
    : () => <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />;

  return (
    <div className={`mt-6 p-4 ${bgColor} border ${borderColor} rounded-lg`}>
      <div className="flex items-center space-x-3">
        <svg className={`w-6 h-6 ${isError ? 'text-red-400' : 'text-green-400'}`} fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <Icon />
        </svg>
        <p className={`${textColor} text-sm font-medium`}>{message}</p>
      </div>
    </div>
  );
};

export default Notification;
