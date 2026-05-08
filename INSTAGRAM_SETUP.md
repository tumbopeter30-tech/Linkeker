# Instagram Integration Guide

This platform is specifically designed for Instagram content management and scheduling.

## Setting Up Instagram Integration

### Prerequisites
- Instagram Business Account (not a personal account)
- Facebook Business Manager account
- Instagram Business Account connected to Facebook Page

### Step 1: Create a Facebook App

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Click "Get Started" or "My Apps"
3. Select "Create App"
4. Choose "Business" as the app type
5. Fill in app details:
   - App Name: "Content Platform"
   - App Contact Email: Your email
   - App Purpose: Content Management
6. Create the app

### Step 2: Set Up Instagram Graph API

1. In your Facebook App dashboard, go to "Settings" > "Basic"
2. Copy your **App ID** and **App Secret** (keep App Secret private!)
3. Go to "Products" and add "Instagram Graph API"
4. Go to "Tools" > "Graph API Explorer"
5. Select your app from the dropdown

### Step 3: Get Instagram Business Account Token

1. In Graph API Explorer, select `GET` method
2. Change the path to: `me/accounts`
3. Add permissions: `instagram_business_account`
4. Click "Get Token"
5. Select your Facebook Page connected to Instagram
6. Generate a long-lived access token:
   ```
   GET /oauth/access_token?
   grant_type=fb_exchange_token&
   client_id={app-id}&
   client_secret={app-secret}&
   fb_exchange_token={short_lived_token}
   ```

### Step 4: Get Instagram Business Account ID

1. Run this query in Graph API Explorer:
   ```
   GET me/accounts?fields=instagram_business_account
   ```
2. You'll get a response with your Instagram Business Account ID

### Step 5: Configure in Content Platform

1. Open the app and go to user profile settings
2. Navigate to "Instagram Settings"
3. Paste your **Access Token** (the long-lived one)
4. The platform will automatically verify and save your Instagram Business Account

### Step 6: Verify Webhook (Optional)

To receive real-time notifications about your posts:

1. In Facebook App settings, go to "Messenger" > "Settings"
2. Add Webhook URL: `https://yourdomain.com/api/webhooks/instagram`
3. Verify Token: Use any random string
4. Subscribe to Instagram events

## Using Instagram in the Platform

### Connect Your Account
1. Login to Content Platform
2. Go to Profile Settings
3. Click "Connect Instagram"
4. Paste your access token
5. Save

### Schedule a Post
1. Upload an image or video
2. Optionally apply a template from CapCut or Canva
3. Click "Schedule"
4. Set:
   - **Date & Time**: When to publish
   - **Caption**: Post caption/description
   - **Hashtags**: Add relevant hashtags
5. Click "Schedule Post"
6. Content will automatically publish to Instagram at the set time

### Supported Content Types
- **Images**: JPG, PNG, GIF
- **Videos**: MP4, MOV, AVI, WebM (up to 500MB)
- **Captions**: Up to 2,200 characters
- **Hashtags**: Up to 30 hashtags per post

## Instagram Content Requirements

### Image Specifications
- Aspect Ratio: 1:1 (Square), 4:5 (Portrait), 1.91:1 (Landscape)
- Minimum dimensions: 600 x 600 pixels
- Maximum file size: 100 MB
- Supported formats: JPG, PNG, GIF, WEBP

### Video Specifications
- Aspect Ratio: 1:1 (Square), 4:5 (Vertical), 16:9 (Horizontal)
- Frame Rate: 23-60 fps
- Duration: 3 seconds to 60 minutes
- Bitrate: 5,000 kbps to 17,000 kbps
- Maximum file size: 4 GB
- Supported formats: MP4, MOV, AVI, WEBM

### Caption Guidelines
- Up to 2,200 characters
- Hashtags count toward limit
- Links are clickable
- Mentions (@username) tag people

## Troubleshooting

### "Invalid Access Token"
- Check that token hasn't expired
- Regenerate a new long-lived token
- Ensure token has `instagram_business_account` permission

### "Account Not Connected"
- Verify Instagram Business Account setup
- Check that Facebook Page is connected to Instagram
- Ensure account is Business Account, not Personal

### "Publish Failed"
- Check content meets Instagram specifications
- Verify hashtags and mentions are valid
- Ensure caption doesn't contain banned words
- Check for copyright issues (music, images)

### "Token Expired"
- Implement token refresh logic (coming soon)
- For now, get a new long-lived token and update in settings

## API References

### Instagram Graph API Documentation
- [Official Docs](https://developers.facebook.com/docs/instagram-api)
- [Content Publishing](https://developers.facebook.com/docs/instagram-api/reference/ig-user/media)
- [Insights](https://developers.facebook.com/docs/instagram-api/reference/ig-media/insights)

### Rate Limits
- 200 calls per hour per user token
- 10,000 calls per hour per app

## Security Notes

1. **Never share your access token** - Treat it like a password
2. **Use long-lived tokens** - They last 60 days and auto-refresh
3. **Rotate tokens regularly** - Generate new tokens every 30 days
4. **Use HTTPS only** - Ensure all communications are encrypted
5. **Store tokens securely** - Use environment variables, never hardcode

## Privacy

All your Instagram data:
- Is stored securely on our servers
- Is encrypted in transit and at rest
- Is never shared with third parties
- Can be deleted anytime from settings

## Scheduling Best Practices

1. **Post Times**
   - Instagram Reels: 10 AM - 2 PM (local time)
   - Feed Posts: 6 AM - 9 AM, 5 PM - 7 PM
   - Stories: 6 AM - 9 AM, 6 PM - 9 PM

2. **Hashtag Strategy**
   - Use 15-30 hashtags per post
   - Mix popular and niche hashtags
   - Create branded hashtags
   - Avoid banned/shadowbanned hashtags

3. **Caption Tips**
   - Write engaging, authentic captions
   - Use line breaks for readability
   - Add call-to-action (CTA)
   - Ask questions to boost engagement

4. **Content Quality**
   - Use high-resolution images
   - Maintain consistent branding
   - Post consistently (at least 2-3 times per week)
   - Engage with comments within first hour

## Support

For issues with Instagram integration:
1. Check this guide first
2. Review Instagram API documentation
3. Contact support with:
   - Error message
   - Screenshots
   - Steps to reproduce
   - Your app ID (not token)
