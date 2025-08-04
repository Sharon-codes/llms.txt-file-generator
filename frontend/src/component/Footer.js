import React from 'react';

// A simple, presentational component for the page footer.
const Footer = () => (
  <footer className="text-center text-gray-500 text-sm">
    <p>&copy; {new Date().getFullYear()} Siftly. All rights reserved.</p>
  </footer>
);

export default Footer;
