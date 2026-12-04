---
layout: page
permalink: /publications/
title: Publications
description: Research papers and public preprints, grouped by year and ordered by month, with links to primary sources.
nav: true
nav_order: 3
---

<!-- _pages/publications.md -->

<!-- Bibsearch Feature -->

{% include bib_search.liquid %}

<div class="publications">

{% bibliography %}

</div>

{% if site.data.publications_status %}

<p class="small text-muted">Metadata checked for {{ site.data.publications_status.records_checked | size }} arXiv records on {{ site.data.publications_status.last_successful_refresh | date: "%B %-d, %Y" }}. This records the latest update batch; it is not a completeness claim for the full bibliography.</p>
{% endif %}
