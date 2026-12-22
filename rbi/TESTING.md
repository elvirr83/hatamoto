# RBI News release gates

Status: pending execution. Do not publish as production-ready until all gates pass.

1. Run the RBI News validation workflow and inspect logs; verify the container CLI path if the check cannot start.
2. Start the isolated development compose stack documented in rbi/README.md; complete initial setup.
3. Install and activate the theme using the documented theme dev or package workflow; verify it does not silently fall back to the default.
4. Create demo drafts on the test database, assign categories and images, publish selected entries. Verify homepage, article, search, archives, taxonomy, 404 and comments.
5. Test widths 360, 768 and 1440 px, keyboard navigation, both color modes, all layout settings and empty content.
6. Test empty and populated advertising slots, invalid URLs, and external image restrictions. Verify security headers and HTTPS in staging.
7. Verify metadata, canonical URLs, sitemap, RSS and cache invalidation after publication.
8. Review inherited English UI and admin localization gaps. Confirm backup and restore before production deployment.

No live deployment or successful runtime test is claimed by this checklist.
