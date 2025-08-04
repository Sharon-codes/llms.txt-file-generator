import React, { useState } from 'react';
import { Button } from '../components/ui/button';
import { Input } from '../components/ui/input';
import { Label } from '../components/ui/label';

// This component encapsulates the entire form logic.
const ScrapeForm = ({ onSubmit, loading }) => {
  const [url, setUrl] = useState('');
  const [email, setEmail] = useState('');

  // The local handleSubmit calls the onSubmit prop passed from App.js
  const handleSubmit = (e) => {
    e.preventDefault();
    if (!loading) {
      onSubmit(url, email);
    }
  };

  return (
    <div className="space-y-6">
      <div className="text-center space-y-2">
        <h2 className="text-xl font-semibold text-foreground">Extract Website Content</h2>
        <p className="text-sm text-muted-foreground">Enter a website URL to extract and analyze its content</p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-8">
        <div className="space-y-6">
          <div className="space-y-3">
            <Label htmlFor="url" className="text-sm font-medium">Website URL</Label>
            <Input
              type="url"
              id="url"
              value={url}
              onChange={(e) => setUrl(e.target.value)}
              placeholder="https://example.com"
              className="h-12 text-base"
              required
            />
            <p className="text-xs text-muted-foreground">The website you want to scrape and analyze</p>
          </div>

          <div className="space-y-3">
            <Label htmlFor="email" className="text-sm font-medium">Email Address</Label>
            <Input
              type="email"
              id="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="you@example.com"
              className="h-12 text-base"
              required
            />
            <p className="text-xs text-muted-foreground">We'll send the results to this email address</p>
          </div>
        </div>

        <Button 
          type="submit" 
          disabled={loading} 
          size="lg" 
          className="w-full h-12 text-base font-medium"
        >
          {loading ? (
            <>
              <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-current mr-2"></div>
              Processing...
            </>
          ) : (
            'Start Extraction'
          )}
        </Button>
      </form>
    </div>
  );
};

export default ScrapeForm;
