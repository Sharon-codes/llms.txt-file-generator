import React from 'react';

// A simple button for downloading the result file.
const DownloadButton = () => (
  <div className="mt-6 text-center">
    <a
      href="http://127.0.0.1:5000/download"
      className="inline-flex items-center space-x-2 bg-white/10 hover:bg-white/20 text-white font-medium py-2 px-4 rounded-lg transition-all duration-200 transform hover:scale-105 border border-white/10"
    >
      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" /></svg>
      <span>Download llms.txt</span>
    </a>
  </div>
);

export default DownloadButton;
