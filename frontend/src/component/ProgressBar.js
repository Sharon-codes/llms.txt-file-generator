import React from 'react';
import { Progress } from '../components/ui/progress';

// Displays the progress bar and status text during loading.
const ProgressBar = ({ progress }) => (
  <div className="mt-8 space-y-3">
    <div className="flex items-center justify-between text-sm">
      <span className="font-medium text-foreground">Sifting Progress</span>
      <span className="font-semibold text-foreground">{progress}%</span>
    </div>
    <Progress value={progress} className="h-3" />
  </div>
);

export default ProgressBar;
