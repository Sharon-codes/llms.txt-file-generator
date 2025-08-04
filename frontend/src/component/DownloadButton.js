import React from 'react';
import { Button } from '../components/ui/button';

// A simple button for downloading the result file.
const DownloadButton = () => (
  <div className="mt-6 text-center">
    <Button asChild variant="outline" size="lg">
      <a href="http://127.0.0.1:5000/download">
        Download llms.txt
      </a>
    </Button>
  </div>
);

export default DownloadButton;
