import React, { useState, useEffect, useRef } from 'react';
import { Card, CardContent } from './components/ui/card';

// Import the modular components (fixed path)
import Header from './component/Header';
import ScrapeForm from './component/ScrapeForm';
import ProgressBar from './component/ProgressBar';
import Notification from './component/Notification';
import DownloadButton from './component/DownloadButton';
import Footer from './component/Footer';

function App() {
  // State is now managed in the top-level App component
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');
  const [progress, setProgress] = useState(0);
  const [showDownload, setShowDownload] = useState(false);
  const eventSourceRef = useRef(null);

  // Effect to clean up the EventSource connection on component unmount
  useEffect(() => {
    const eventSource = eventSourceRef.current;
    return () => {
      if (eventSource) {
        eventSource.close();
      }
    };
  }, []);

  // The main submission handler, passed as a prop to ScrapeForm
  const handleScrapeSubmit = async (url, email) => {
    setLoading(true);
    setMessage('');
    setError('');
    setProgress(0);
    setShowDownload(false);

    if (eventSourceRef.current) {
      eventSourceRef.current.close();
    }

    try {
      const response = await fetch('http://127.0.0.1:5000/scrape', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url, email }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder();

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;

        const chunk = decoder.decode(value);
        const lines = chunk.split('\n');

        for (const line of lines) {
          if (line.startsWith('data: ')) {
            try {
              const data = JSON.parse(line.slice(6));
              
              if (data.progress) {
                setProgress(data.progress);
              }
              if (data.message) {
                setMessage(data.message);
                setShowDownload(true);
                setLoading(false);
                return;
              }
              if (data.error) {
                setError(data.error);
                setLoading(false);
                return;
              }
            } catch (e) {
              console.error('Error parsing SSE data:', e);
            }
          }
        }
      }
    } catch (error) {
      setError('An error occurred while connecting to the server.');
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-background text-foreground">
      <div className="relative flex flex-col items-center justify-center min-h-screen p-6 space-y-8">
        <Header />

        <main className="w-full max-w-md">
          <Card className="shadow-2xl">
            <CardContent className="p-8">
              <ScrapeForm onSubmit={handleScrapeSubmit} loading={loading} />
              
              {loading && <ProgressBar progress={progress} />}
              
              <Notification message={message} type="success" />
              <Notification message={error} type="error" />

              {showDownload && <DownloadButton />}
            </CardContent>
          </Card>
        </main>
        
        <Footer />
      </div>
    </div>
  );
}

export default App;