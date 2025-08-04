import React from 'react';

// Displays the progress bar and status text during loading.
const ProgressBar = ({ progress }) => (
  <div className="mt-8 space-y-3">
    <div className="flex items-center justify-between text-white text-sm">
      <span className="font-medium">Sifting Progress</span>
      <span className="font-semibold">{progress}%</span>
    </div>
    <div className="w-full bg-white/10 rounded-full h-2.5 overflow-hidden">
      <div
        className="bg-gradient-to-r from-blue-400 to-purple-500 h-2.5 rounded-full transition-all duration-300 ease-out"
        style={{ width: `${progress}%` }}
      ></div>
    </div>
  </div>
);

export default ProgressBar;
