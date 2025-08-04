import React from 'react';

// A simple, presentational component for the page header.
const Header = () => (
  <div className="text-center space-y-4">
    {/* Logo */}
    <div className="flex justify-center">
      <img 
        src="/logo.svg" 
        alt="Siftly Logo" 
        className="w-16 h-16"
      />
    </div>
    
    <div>
      <h1 className="text-4xl font-bold text-foreground mb-2">
        Siftly
      </h1>
      <p className="text-muted-foreground text-lg">
        AI-Powered Website Content Extraction
      </p>
    </div>
  </div>
);

export default Header;
