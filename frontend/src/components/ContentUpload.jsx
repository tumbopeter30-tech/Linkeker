import React, { useState } from 'react';
import { useDropzone } from 'react-dropzone';
import { contentService } from '../services/api';

export default function ContentUpload() {
  const [uploading, setUploading] = useState(false);
  const [uploads, setUploads] = useState([]);
  const [formData, setFormData] = useState({ title: '', description: '' });

  const onDrop = async (acceptedFiles) => {
    if (acceptedFiles.length === 0) return;

    setUploading(true);
    for (const file of acceptedFiles) {
      try {
        const data = new FormData();
        data.append('file', file);
        data.append('title', formData.title || file.name);
        data.append('description', formData.description);

        const response = await contentService.uploadContent(data);
        setUploads((prev) => [...prev, response.data.content]);
        setFormData({ title: '', description: '' });
      } catch (error) {
        console.error('Upload failed:', error);
      }
    }
    setUploading(false);
  };

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.jpg', '.jpeg', '.png', '.gif'],
      'video/*': ['.mp4', '.mov', '.avi', '.webm'],
    },
  });

  return (
    <div className="space-y-6">
      {/* Upload Form */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-bold mb-4">Upload Content</h2>

        <div className="mb-4">
          <label className="block text-gray-700 font-medium mb-2">Title</label>
          <input
            type="text"
            value={formData.title}
            onChange={(e) => setFormData({ ...formData, title: e.target.value })}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-purple-600"
            placeholder="Content title"
          />
        </div>

        <div className="mb-4">
          <label className="block text-gray-700 font-medium mb-2">Description</label>
          <textarea
            value={formData.description}
            onChange={(e) => setFormData({ ...formData, description: e.target.value })}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-purple-600"
            placeholder="Content description"
            rows="3"
          />
        </div>

        {/* Drop Zone */}
        <div
          {...getRootProps()}
          className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition ${
            isDragActive
              ? 'border-purple-600 bg-purple-50'
              : 'border-gray-300 hover:border-purple-600'
          }`}
        >
          <input {...getInputProps()} />
          <div className="text-4xl mb-2">📁</div>
          <p className="text-gray-700 font-medium">
            {isDragActive ? 'Drop files here' : 'Drag & drop or click to select'}
          </p>
          <p className="text-gray-500 text-sm">Images (JPG, PNG) or Videos (MP4, MOV)</p>
        </div>
      </div>

      {/* Upload Progress */}
      {uploading && (
        <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
          <p className="text-blue-700">Uploading files...</p>
        </div>
      )}

      {/* Uploaded Contents */}
      {uploads.length > 0 && (
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold mb-4">Recent Uploads</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {uploads.map((content) => (
              <div key={content.id} className="border rounded-lg overflow-hidden">
                <img
                  src={`/uploads/${content.thumbnail_path}`}
                  alt={content.title}
                  className="w-full h-40 object-cover"
                />
                <div className="p-4">
                  <h3 className="font-semibold text-gray-900">{content.title}</h3>
                  <p className="text-sm text-gray-600 mb-2">{content.content_type}</p>
                  <span className={`inline-block px-2 py-1 rounded text-xs font-medium ${
                    content.status === 'ready'
                      ? 'bg-green-100 text-green-800'
                      : 'bg-yellow-100 text-yellow-800'
                  }`}>
                    {content.status}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
