import React, { useState, useEffect } from 'react';
import { scheduleService } from '../services/api';
import { formatDistanceToNow } from 'date-fns';

export default function ScheduleView() {
  const [scheduledPosts, setScheduledPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showScheduleForm, setShowScheduleForm] = useState(false);
  const [formData, setFormData] = useState({
    content_id: '',
    scheduled_time: '',
    timezone: 'UTC',
    caption: '',
    hashtags: [],
  });

  useEffect(() => {
    loadScheduledPosts();
  }, []);

  const loadScheduledPosts = async () => {
    try {
      const response = await scheduleService.getUserScheduledPosts();
      setScheduledPosts(response.data.scheduled_posts);
    } catch (error) {
      console.error('Failed to load scheduled posts:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await scheduleService.createScheduledPost(formData);
      loadScheduledPosts();
      setShowScheduleForm(false);
      setFormData({
        content_id: '',
        scheduled_time: '',
        timezone: 'UTC',
        caption: '',
        hashtags: [],
      });
    } catch (error) {
      console.error('Scheduling failed:', error);
    }
  };

  const handleCancel = async (postId) => {
    if (window.confirm('Cancel this scheduled post?')) {
      try {
        await scheduleService.cancelScheduledPost(postId);
        loadScheduledPosts();
      } catch (error) {
        console.error('Cancel failed:', error);
      }
    }
  };

  if (loading) {
    return <div className="text-center py-10">Loading...</div>;
  }

  return (
    <div className="space-y-6">
      {/* Schedule Form */}
      <div className="bg-white rounded-lg shadow p-6">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-xl font-bold">Schedule Posts</h2>
          <button
            onClick={() => setShowScheduleForm(!showScheduleForm)}
            className="bg-purple-600 text-white px-4 py-2 rounded-lg hover:bg-purple-700"
          >
            {showScheduleForm ? 'Cancel' : 'New Schedule'}
          </button>
        </div>

        {showScheduleForm && (
          <form onSubmit={handleSubmit} className="space-y-4 border-t pt-4">
            <div>
              <label className="block text-gray-700 font-medium mb-2">Date & Time</label>
              <input
                type="datetime-local"
                value={formData.scheduled_time}
                onChange={(e) => setFormData({ ...formData, scheduled_time: e.target.value })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg"
                required
              />
            </div>

            <div>
              <label className="block text-gray-700 font-medium mb-2">Caption</label>
              <textarea
                value={formData.caption}
                onChange={(e) => setFormData({ ...formData, caption: e.target.value })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg"
                rows="3"
              />
            </div>

            <div>
              <label className="block text-gray-700 font-medium mb-2">Platform</label>
              <div className="inline-block px-4 py-2 bg-pink-100 text-pink-800 rounded-lg font-semibold">
                📷 Instagram
              </div>
            </div>

            <button
              type="submit"
              className="w-full bg-purple-600 text-white py-2 rounded-lg hover:bg-purple-700"
            >
              Schedule Post
            </button>
          </form>
        )}
      </div>

      {/* Scheduled Posts List */}
      {scheduledPosts.length > 0 && (
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold mb-4">Upcoming Posts</h2>
          <div className="space-y-4">
            {scheduledPosts
              .filter((post) => post.status === 'scheduled')
              .map((post) => (
                <div key={post.id} className="border rounded-lg p-4 hover:shadow-md transition">
                  <div className="flex justify-between items-start">
                    <div>
                      <p className="font-semibold text-gray-900">{post.caption}</p>
                      <p className="text-sm text-gray-600">
                        📅 {new Date(post.scheduled_time).toLocaleString()}
                      </p>
                      <div className="mt-2">
                        <span className="inline-block px-3 py-1 bg-pink-100 text-pink-800 rounded-full text-xs font-semibold">
                          📷 Instagram
                        </span>
                      </div>
                    </div>
                    <button
                      onClick={() => handleCancel(post.id)}
                      className="text-red-600 hover:text-red-800 font-medium"
                    >
                      Cancel
                    </button>
                  </div>
                </div>
              ))}
          </div>
        </div>
      )}
    </div>
  );
}
