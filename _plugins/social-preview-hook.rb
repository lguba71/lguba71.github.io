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
    doc.data['image'] = image
    doc.data['seo_image_only'] = true
  end
end
