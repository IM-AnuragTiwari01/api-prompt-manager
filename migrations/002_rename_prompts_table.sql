DO $$
BEGIN
    IF to_regclass('public.prompts_docsummary') IS NOT NULL
       AND to_regclass('public.prompts') IS NULL THEN
        ALTER TABLE public.prompts_docsummary RENAME TO prompts;
    END IF;
END
$$;
