# frozen_string_literal: true

# Choose an existing article illustration without changing page.image or post dates.
Jekyll::Hooks.register [:posts, :pages], :pre_render do |doc|
  next unless doc.data['layout'] == 'post'
  next if doc.data['image']

  root = File.expand_path(doc.site.source)
  candidates = []
  candidates << doc.data['social_image'] if doc.data['social_image'].is_a?(String)
  candidates.concat(doc.content.scan(/!\[[^\]\n]*\]\(\s*(\/[A-Za-z0-9_\/\.%-]+\.(?:png|jpe?g|webp))(?:\s+["'][^\n]*?["'])?\s*\)/i).flatten)
  image = candidates.find do |path|
    next false unless path.match?(%r{\A/(?!/)[A-Za-z0-9_/\.%-]+\.(?:png|jpe?g|webp)\z}i)
    file = File.expand_path(path.delete_prefix('/'), root)
    file.start_with?(root + File::SEPARATOR) && File.file?(file)
  end
  if image
    if image.match?(/\.webp\z/i)
      preview = '/assets/img/social/' + image.delete_prefix('/').gsub('/', '__') + '.jpg'
      image = File.file?(File.join(root, preview.delete_prefix('/'))) ? preview : nil
    end
    doc.data['resolved_social_image'] = image if image
  end
end

Jekyll::Hooks.register [:posts, :pages], :post_render do |doc|
  image = doc.data['resolved_social_image']
  next unless image && doc.output

  base = doc.site.config['url'].to_s.sub(%r{/+$}, '') + doc.site.config['baseurl'].to_s.sub(%r{/+$}, '')
  fallback = base + doc.site.config['social_preview_image'].to_s
  next if fallback == base

  # Replace only the existing fallback metadata, never the visible article.
  doc.output = doc.output.sub(%r{<head\b[^>]*>.*?</head>}mi) do |head|
    head.gsub(/<meta\b[^>]*>/i) do |tag|
      if tag.match?(/\b(?:property|name)\s*=\s*(?:"(?:og:image|twitter:image)"|'(?:og:image|twitter:image)'|(?:og:image|twitter:image)(?=\s|\/?>))/i)
        tag.sub(/\bcontent\s*=\s*(?:"#{Regexp.escape(fallback)}"|'#{Regexp.escape(fallback)}'|#{Regexp.escape(fallback)}(?=\s|\/?>))/) { "content=\"#{base}#{image}\"" }
      else
        tag
      end
    end
  end
end
