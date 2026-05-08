import React, { useState, useEffect } from 'react';
import { contentService } from '../services/api';

export default function ContentGallery() {
  const [contents, setContents] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadContents();
  }, []);

  const loadContents = async () => {
    try {
      const response = await contentService.getUserContents();
      setContents(response.data.contents);
    } catch (error) {
      console.error('Failed to load contents:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (contentId) => {
    if (window.confirm('Delete this content?')) {
      try {
        await contentService.deleteContent(contentId);
        setContents((prev) => prev.filter((c) => c.id !== contentId));
      } catch (error) {
        console.error('Delete failed:', error);
      }
    }
  };

  if (loading) {
    return <div className="text-center py-10">Loading...</div>;
  }

  if (contents.length === 0) {
    return (
      <div className="bg-white rounded-lg shadow p-8 text-center">
        <p className="text-gray-500 text-lg">No content uploaded yet</p>
      </div>
    );
  }

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <h2 className="text-xl font-bold mb-4">My Contents</h2>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {contents.map((content) => (
          <div key={content.id} className="border rounded-lg overflow-hidden hover:shadow-lg transition">
            <img
              src={`/uploads/${content.thumbnail_path}`}
              alt={content.title}
              className="w-full h-40 object-cover"
            />
            <div className="p-4">
              <h3 className="font-semibold text-gray-900 truncate">{content.title}</h3>
              <p className="text-sm text-gray-600 mb-3">{content.content_type}</p>
              <div className="flex gap-2">
                <button className="flex-1 bg-purple-600 text-white text-sm py-2 rounded hover:bg-purple-700">
                  Schedule
                </button>
                <button
                  onClick={() => handleDelete(content.id)}
                  className="flex-1 bg-red-600 text-white text-sm py-2 rounded hover:bg-red-700"
                >
                  Delete
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
